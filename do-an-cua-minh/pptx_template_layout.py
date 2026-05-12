from __future__ import annotations

import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


PPT_NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
for prefix, uri in PPT_NS.items():
    ET.register_namespace(prefix, uri)

PPT_RED = "ED161C"
PPT_PALE_RED = "FFE9E9"
PPT_BLACK = "111111"
PPT_GRAY = "666666"


def ppt_tag(prefix: str, name: str) -> str:
    return f"{{{PPT_NS[prefix]}}}{name}"


def ppt_child(parent: ET.Element, prefix: str, name: str) -> ET.Element:
    child = parent.find(f"{prefix}:{name}", PPT_NS)
    if child is None:
        child = ET.SubElement(parent, ppt_tag(prefix, name))
    return child


def ppt_text(element: ET.Element) -> str:
    return "".join(node.text or "" for node in element.findall(".//a:t", PPT_NS)).strip()


def ppt_max_shape_id(sp_tree: ET.Element) -> int:
    ids = []
    for node in sp_tree.findall(".//p:cNvPr", PPT_NS):
        value = node.get("id")
        if value and value.isdigit():
            ids.append(int(value))
    return max(ids, default=1)


def ppt_remove_existing_theme_shapes(sp_tree: ET.Element) -> None:
    for shape in list(sp_tree):
        c_nv_pr = shape.find(".//p:cNvPr", PPT_NS)
        if c_nv_pr is None:
            continue
        if (c_nv_pr.get("name") or "").startswith("EC201 theme"):
            sp_tree.remove(shape)


def ppt_xfrm(properties: ET.Element, x: int, y: int, cx: int, cy: int) -> ET.Element:
    xfrm = properties.find("a:xfrm", PPT_NS)
    if xfrm is None:
        xfrm = ET.Element(ppt_tag("a", "xfrm"))
        properties.insert(0, xfrm)
    off = ppt_child(xfrm, "a", "off")
    off.set("x", str(x))
    off.set("y", str(y))
    ext = ppt_child(xfrm, "a", "ext")
    ext.set("cx", str(cx))
    ext.set("cy", str(cy))
    return xfrm


def ppt_solid_fill(parent: ET.Element, color: str) -> ET.Element:
    for existing in parent.findall("a:solidFill", PPT_NS):
        parent.remove(existing)
    fill = ET.SubElement(parent, ppt_tag("a", "solidFill"))
    ET.SubElement(fill, ppt_tag("a", "srgbClr")).set("val", color)
    return fill


def ppt_no_fill(parent: ET.Element) -> ET.Element:
    for name in ("solidFill", "noFill", "gradFill", "blipFill"):
        for existing in parent.findall(f"a:{name}", PPT_NS):
            parent.remove(existing)
    return ET.SubElement(parent, ppt_tag("a", "noFill"))


def ppt_make_shape(
    shape_id: int,
    name: str,
    *,
    x: int,
    y: int,
    cx: int,
    cy: int,
    fill: str,
) -> ET.Element:
    shape = ET.Element(ppt_tag("p", "sp"))
    nv = ET.SubElement(shape, ppt_tag("p", "nvSpPr"))
    ET.SubElement(nv, ppt_tag("p", "cNvPr"), {"id": str(shape_id), "name": name})
    ET.SubElement(nv, ppt_tag("p", "cNvSpPr"))
    ET.SubElement(nv, ppt_tag("p", "nvPr"))
    properties = ET.SubElement(shape, ppt_tag("p", "spPr"))
    ppt_xfrm(properties, x, y, cx, cy)
    geometry = ET.SubElement(properties, ppt_tag("a", "prstGeom"), {"prst": "rect"})
    ET.SubElement(geometry, ppt_tag("a", "avLst"))
    ppt_solid_fill(properties, fill)
    line = ET.SubElement(properties, ppt_tag("a", "ln"))
    ET.SubElement(line, ppt_tag("a", "noFill"))
    return shape


def ppt_make_text_box(
    shape_id: int,
    name: str,
    text: str,
    *,
    x: int,
    y: int,
    cx: int,
    cy: int,
    size: int,
    color: str,
    bold: bool = False,
    align: str = "l",
) -> ET.Element:
    shape = ET.Element(ppt_tag("p", "sp"))
    nv = ET.SubElement(shape, ppt_tag("p", "nvSpPr"))
    ET.SubElement(nv, ppt_tag("p", "cNvPr"), {"id": str(shape_id), "name": name})
    ET.SubElement(nv, ppt_tag("p", "cNvSpPr"), {"txBox": "1"})
    ET.SubElement(nv, ppt_tag("p", "nvPr"))
    properties = ET.SubElement(shape, ppt_tag("p", "spPr"))
    ppt_xfrm(properties, x, y, cx, cy)
    geometry = ET.SubElement(properties, ppt_tag("a", "prstGeom"), {"prst": "rect"})
    ET.SubElement(geometry, ppt_tag("a", "avLst"))
    ppt_no_fill(properties)
    line = ET.SubElement(properties, ppt_tag("a", "ln"))
    ET.SubElement(line, ppt_tag("a", "noFill"))

    text_body = ET.SubElement(shape, ppt_tag("p", "txBody"))
    ET.SubElement(text_body, ppt_tag("a", "bodyPr"), {"wrap": "square"})
    ET.SubElement(text_body, ppt_tag("a", "lstStyle"))
    paragraph = ET.SubElement(text_body, ppt_tag("a", "p"))
    ET.SubElement(paragraph, ppt_tag("a", "pPr"), {"algn": align})
    run = ET.SubElement(paragraph, ppt_tag("a", "r"))
    run_properties = ET.SubElement(
        run,
        ppt_tag("a", "rPr"),
        {"lang": "vi-VN", "sz": str(size), "b": "1" if bold else "0"},
    )
    ppt_solid_fill(run_properties, color)
    ET.SubElement(run_properties, ppt_tag("a", "latin"), {"typeface": "Times New Roman"})
    ET.SubElement(run_properties, ppt_tag("a", "cs"), {"typeface": "Times New Roman"})
    text_node = ET.SubElement(run, ppt_tag("a", "t"))
    text_node.text = text
    ET.SubElement(paragraph, ppt_tag("a", "endParaRPr"), {"lang": "vi-VN"})
    return shape


def ppt_shape_placeholder_type(shape: ET.Element) -> str:
    placeholder = shape.find("p:nvSpPr/p:nvPr/p:ph", PPT_NS)
    if placeholder is None:
        return ""
    return placeholder.get("type") or ""


def ppt_shape_placeholder_idx(shape: ET.Element) -> str:
    placeholder = shape.find("p:nvSpPr/p:nvPr/p:ph", PPT_NS)
    if placeholder is None:
        return ""
    return placeholder.get("idx") or ""


def ppt_set_text_style(shape: ET.Element, *, size: int, color: str, bold: bool = False) -> None:
    for run in shape.findall(".//a:r", PPT_NS):
        run_properties = run.find("a:rPr", PPT_NS)
        if run_properties is None:
            run_properties = ET.Element(ppt_tag("a", "rPr"))
            run.insert(0, run_properties)
        run_properties.set("lang", "vi-VN")
        run_properties.set("sz", str(size))
        run_properties.set("b", "1" if bold else "0")
        ppt_solid_fill(run_properties, color)
        latin = run_properties.find("a:latin", PPT_NS)
        if latin is None:
            latin = ET.SubElement(run_properties, ppt_tag("a", "latin"))
        latin.set("typeface", "Times New Roman")
        complex_script = run_properties.find("a:cs", PPT_NS)
        if complex_script is None:
            complex_script = ET.SubElement(run_properties, ppt_tag("a", "cs"))
        complex_script.set("typeface", "Times New Roman")

    for paragraph_properties in shape.findall(".//a:pPr", PPT_NS):
        default_properties = paragraph_properties.find("a:defRPr", PPT_NS)
        if default_properties is None:
            default_properties = ET.SubElement(paragraph_properties, ppt_tag("a", "defRPr"))
        default_properties.set("sz", str(size))
        default_properties.set("b", "1" if bold else "0")
        ppt_solid_fill(default_properties, color)


def ppt_set_shape_plain_text(shape: ET.Element, text: str) -> None:
    text_nodes = shape.findall(".//a:t", PPT_NS)
    if not text_nodes:
        return
    text_nodes[0].text = text
    for node in text_nodes[1:]:
        node.text = ""


def ppt_set_shape_box(shape: ET.Element, *, x: int, y: int, cx: int, cy: int) -> None:
    properties = ppt_child(shape, "p", "spPr")
    ppt_xfrm(properties, x, y, cx, cy)


def ppt_style_existing_text(slide_root: ET.Element, slide_number: int) -> None:
    for shape in slide_root.findall(".//p:sp", PPT_NS):
        c_nv_pr = shape.find(".//p:cNvPr", PPT_NS)
        if c_nv_pr is not None and (c_nv_pr.get("name") or "").startswith("EC201 theme"):
            continue
        text = ppt_text(shape)
        if not text:
            continue
        placeholder_type = ppt_shape_placeholder_type(shape)
        placeholder_idx = ppt_shape_placeholder_idx(shape)

        if slide_number == 1 and placeholder_type == "ctrTitle":
            ppt_set_shape_box(shape, x=650000, y=1120000, cx=7800000, cy=950000)
            ppt_set_text_style(shape, size=3200, color=PPT_BLACK, bold=True)
            continue
        if slide_number == 1 and placeholder_type == "subTitle":
            ppt_set_shape_plain_text(
                shape,
                "Giao hàng O2O, xử lý sau bán và mô phỏng BPMS bằng Camunda Platform 7",
            )
            ppt_set_shape_box(shape, x=900000, y=2450000, cx=7200000, cy=1250000)
            ppt_set_text_style(shape, size=1900, color=PPT_GRAY, bold=True)
            continue
        if placeholder_type in {"title", "ctrTitle"}:
            ppt_set_shape_box(shape, x=620000, y=420000, cx=8050000, cy=700000)
            ppt_set_text_style(shape, size=2700, color=PPT_BLACK, bold=True)
            continue
        if placeholder_idx == "10":
            ppt_set_shape_box(shape, x=510000, y=4750000, cx=3200000, cy=260000)
            ppt_set_text_style(shape, size=900, color=PPT_GRAY)
            continue
        ppt_set_shape_box(shape, x=820000, y=1320000, cx=7800000, cy=3350000)
        ppt_set_text_style(shape, size=1550, color=PPT_BLACK)


def ppt_style_tables(slide_root: ET.Element) -> None:
    for run_properties in slide_root.findall(".//a:tbl//a:rPr", PPT_NS):
        run_properties.set("lang", "vi-VN")
        run_properties.set("sz", "1250")
        ppt_solid_fill(run_properties, PPT_BLACK)
        latin = run_properties.find("a:latin", PPT_NS)
        if latin is None:
            latin = ET.SubElement(run_properties, ppt_tag("a", "latin"))
        latin.set("typeface", "Times New Roman")


def ppt_insert_theme_shapes(slide_root: ET.Element, slide_number: int) -> None:
    sp_tree = slide_root.find("p:cSld/p:spTree", PPT_NS)
    if sp_tree is None:
        return
    ppt_remove_existing_theme_shapes(sp_tree)
    shape_id = ppt_max_shape_id(sp_tree) + 1

    theme_shapes = [
        ppt_make_shape(
            shape_id,
            "EC201 theme pale corner",
            x=0,
            y=0,
            cx=1550000,
            cy=820000,
            fill=PPT_PALE_RED,
        ),
        ppt_make_shape(
            shape_id + 1,
            "EC201 theme red corner",
            x=0,
            y=0,
            cx=210000,
            cy=980000,
            fill=PPT_RED,
        ),
        ppt_make_shape(
            shape_id + 2,
            "EC201 theme bottom line",
            x=520000,
            y=4720000,
            cx=8050000,
            cy=18000,
            fill=PPT_BLACK,
        ),
        ppt_make_shape(
            shape_id + 3,
            "EC201 theme footer mark",
            x=0,
            y=4698000,
            cx=430000,
            cy=70000,
            fill=PPT_RED,
        ),
    ]

    if slide_number == 1:
        theme_shapes.extend(
            [
                ppt_make_text_box(
                    shape_id + 5,
                    "EC201 theme cover label",
                    "PHÂN TÍCH QUY TRÌNH NGHIỆP VỤ",
                    x=700000,
                    y=520000,
                    cx=7800000,
                    cy=410000,
                    size=1950,
                    color=PPT_RED,
                    bold=True,
                    align="ctr",
                ),
                ppt_make_text_box(
                    shape_id + 6,
                    "EC201 theme cover group",
                    "Nhóm 11 | EC201.Q22 | 24520007",
                    x=6100000,
                    y=4500000,
                    cx=2400000,
                    cy=300000,
                    size=900,
                    color=PPT_BLACK,
                    align="r",
                ),
            ]
        )
    else:
        theme_shapes.append(
            ppt_make_text_box(
                shape_id + 4,
                "EC201 theme footer",
                "Nhóm 11 | EC201.Q22 | FPT Long Châu",
                x=610000,
                y=4770000,
                cx=4200000,
                cy=250000,
                size=850,
                color=PPT_GRAY,
            )
        )

    for offset, shape in enumerate(theme_shapes):
        sp_tree.insert(2 + offset, shape)


def patch_slide_xml(slide_xml: bytes, slide_number: int) -> bytes:
    slide_root = ET.fromstring(slide_xml)
    ppt_insert_theme_shapes(slide_root, slide_number)
    ppt_style_existing_text(slide_root, slide_number)
    ppt_style_tables(slide_root)
    return ET.tostring(slide_root, encoding="utf-8", xml_declaration=True)


def patch_pptx_layout(path: Path, reference_pptx: Path) -> None:
    if not reference_pptx.exists():
        raise RuntimeError(f"Missing reference PPTX: {reference_pptx}")

    temporary = path.with_suffix(".tmp.pptx")
    with zipfile.ZipFile(path) as source, zipfile.ZipFile(
        temporary, "w", compression=zipfile.ZIP_DEFLATED
    ) as target:
        for item in source.infolist():
            data = source.read(item.filename)
            match = re.fullmatch(r"ppt/slides/slide(\d+)\.xml", item.filename)
            if match:
                data = patch_slide_xml(data, int(match.group(1)))
            target.writestr(item, data)
    temporary.replace(path)
