from __future__ import annotations

import copy
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
PROJECT_DIR = ROOT / "do-an-cua-minh"
REFERENCE_DIR = ROOT / "tham-khao-cua-ban"
TEMPLATE_DOCX = REFERENCE_DIR / "Nhóm_7_Đồ_án_giữa_kỳ.docx"
CONTENT_DOCX = PROJECT_DIR / ".build" / "EC201-FPT-Long-Chau-report-source.docx"
OUTPUT_DOCX = PROJECT_DIR / "deliverables" / "EC201-FPT-Long-Chau-report-FINAL.docx"

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
W = NS["w"]
ET.register_namespace("w", W)
ET.register_namespace("wpc", "http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas")
ET.register_namespace("cx", "http://schemas.microsoft.com/office/drawing/2014/chartex")
ET.register_namespace("cx1", "http://schemas.microsoft.com/office/drawing/2015/9/8/chartex")
ET.register_namespace("cx2", "http://schemas.microsoft.com/office/drawing/2015/10/21/chartex")
ET.register_namespace("cx3", "http://schemas.microsoft.com/office/drawing/2016/5/9/8/chartex")
ET.register_namespace("cx4", "http://schemas.microsoft.com/office/drawing/2016/5/10/21/chartex")
ET.register_namespace("cx5", "http://schemas.microsoft.com/office/drawing/2016/5/11/11/chartex")
ET.register_namespace("cx6", "http://schemas.microsoft.com/office/drawing/2016/5/12/9/chartex")
ET.register_namespace("cx7", "http://schemas.microsoft.com/office/drawing/2016/5/13/3/chartex")
ET.register_namespace("cx8", "http://schemas.microsoft.com/office/drawing/2016/5/14/5/chartex")
ET.register_namespace("mc", "http://schemas.openxmlformats.org/markup-compatibility/2006")
ET.register_namespace("o", "urn:schemas-microsoft-com:office:office")
ET.register_namespace("r", "http://schemas.openxmlformats.org/officeDocument/2006/relationships")
ET.register_namespace("m", "http://schemas.openxmlformats.org/officeDocument/2006/math")
ET.register_namespace("v", "urn:schemas-microsoft-com:vml")
ET.register_namespace("wp14", "http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing")
ET.register_namespace("wp", "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing")
ET.register_namespace("w10", "urn:schemas-microsoft-com:office:word")
ET.register_namespace("w14", "http://schemas.microsoft.com/office/word/2010/wordml")
ET.register_namespace("w15", "http://schemas.microsoft.com/office/word/2012/wordml")
ET.register_namespace("w16", "http://schemas.microsoft.com/office/word/2018/wordml")
ET.register_namespace("wpg", "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup")
ET.register_namespace("wps", "http://schemas.microsoft.com/office/word/2010/wordprocessingShape")
ET.register_namespace("a", "http://schemas.openxmlformats.org/drawingml/2006/main")
ET.register_namespace("pic", "http://schemas.openxmlformats.org/drawingml/2006/picture")
ET.register_namespace("cp", "http://schemas.openxmlformats.org/package/2006/metadata/core-properties")
ET.register_namespace("dc", "http://purl.org/dc/elements/1.1/")
ET.register_namespace("dcterms", "http://purl.org/dc/terms/")
ET.register_namespace("dcmitype", "http://purl.org/dc/dcmitype/")
ET.register_namespace("xsi", "http://www.w3.org/2001/XMLSchema-instance")


TOPIC_TITLE = (
    "Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, "
    "giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu"
)


EXACT_REPLACEMENTS = {
    "Giảng viên hướng dẫn: ThS. Trình Trọng Tín": "Giảng viên hướng dẫn: Lý Đoàn Duy Khánh",
    "Nguyễn Đình Hoàng     23520528": "Đan Nguyễn Nguyên Chương     24520007",
    "Nguyễn Đình Hoàng 23520528": "Đan Nguyễn Nguyên Chương     24520007",
    "Nguyễn Ngọc Thảo Uyên    24521971": "",
    "Nguyễn Phan Thùy Linh    24520965": "",
    "Trần Ngọc Minh Tuyền    24521962": "",
    "Vũ Thị Khánh Linh             24520973": "",
    "Lê Thị Thanh Nguyên         24521180": "",
    "Nhóm 7 - lớp EC201.Q21": "Nhóm 11 - lớp EC201.Q22",
    "Phân tích quy trình nghiệp vụ của Ngân hàng TMCP Kỹ thương Việt Nam (Techcombank)": TOPIC_TITLE,
}

PARTIAL_REPLACEMENTS = {
    "thầy Trình Trọng Tín": "thầy Lý Đoàn Duy Khánh",
    "Cô/Thầy": "Thầy",
    "Nhóm 7 - lớp EC201.Q21": "Nhóm 11 - lớp EC201.Q22",
}

REMOVED_FRONTMATTER_PARAGRAPHS = {
    "Nguyễn Ngọc Thảo Uyên    24521971",
    "Nguyễn Phan Thùy Linh    24520965",
    "Trần Ngọc Minh Tuyền    24521962",
    "Vũ Thị Khánh Linh             24520973",
    "Lê Thị Thanh Nguyên         24521180",
}

PARAGRAPH_STYLE_REPLACEMENTS = {
    "BlockText": "BT",
    "BodyText": "BT",
    "FirstParagraph": "BT",
    "Compact": "-",
}

TABLE_STYLE_REPLACEMENTS = {
    "Table": "TableGrid",
}

RUN_STYLES_TO_REMOVE = {
    "VerbatimChar",
}

XML_TEXT_REPLACEMENTS = {
    "MẪU BÁO CÁO ĐỒ ÁN CUỐI KÌ SM": "BÁO CÁO GIỮA KỲ EC201.Q22",
}

FORBIDDEN_TEXT = {
    "Nhóm 7",
    "Nhóm 13",
    "EC201.Q21",
    "Trình Trọng Tín",
    "Techcombank",
    "MẪU BÁO CÁO",
    "Nakot",
}

REQUIRED_TEXT = {
    "Nhóm 11 - lớp EC201.Q22",
    "Lý Đoàn Duy Khánh",
    "Đan Nguyễn Nguyên Chương",
    "24520007",
    "FPT Long Châu",
}

CORE_NS = {
    "cp": "http://schemas.openxmlformats.org/package/2006/metadata/core-properties",
    "dc": "http://purl.org/dc/elements/1.1/",
    "dcterms": "http://purl.org/dc/terms/",
    "xsi": "http://www.w3.org/2001/XMLSchema-instance",
}


def text_of(element: ET.Element) -> str:
    return "".join(node.text or "" for node in element.findall(".//w:t", NS))


def set_paragraph_text(paragraph: ET.Element, text: str) -> None:
    text_nodes = paragraph.findall(".//w:t", NS)
    if not text_nodes:
        return
    text_nodes[0].text = text
    if text.startswith(" ") or text.endswith(" "):
        text_nodes[0].set(f"{{{W}}}space", "preserve")
    for node in text_nodes[1:]:
        node.text = ""


def iter_paragraphs_with_parent(element: ET.Element) -> list[tuple[ET.Element | None, ET.Element]]:
    paragraphs = []
    if element.tag == f"{{{W}}}p":
        paragraphs.append((None, element))
    for child in list(element):
        for parent, paragraph in iter_paragraphs_with_parent(child):
            paragraphs.append((parent if parent is not None else element, paragraph))
    return paragraphs


def patch_frontmatter_text(front_children: list[ET.Element]) -> None:
    for child in front_children:
        for parent, paragraph in iter_paragraphs_with_parent(child):
            text = text_of(paragraph).strip()
            if not text:
                continue
            if parent is not None and text in REMOVED_FRONTMATTER_PARAGRAPHS:
                parent.remove(paragraph)
                continue
            if text in EXACT_REPLACEMENTS:
                set_paragraph_text(paragraph, EXACT_REPLACEMENTS[text])
                continue
            patched = text
            for old, new in PARTIAL_REPLACEMENTS.items():
                patched = patched.replace(old, new)
            if patched != text:
                set_paragraph_text(paragraph, patched)


def normalize_content_styles(content_children: list[ET.Element]) -> None:
    for child in content_children:
        for _, paragraph in iter_paragraphs_with_parent(child):
            paragraph_properties = paragraph.find("w:pPr", NS)
            if paragraph_properties is None:
                continue

            paragraph_style = paragraph_properties.find("w:pStyle", NS)
            if paragraph_style is not None:
                current_style = paragraph_style.get(f"{{{W}}}val")
                replacement_style = PARAGRAPH_STYLE_REPLACEMENTS.get(current_style)
                if replacement_style is not None:
                    paragraph_style.set(f"{{{W}}}val", replacement_style)
                    numbering = paragraph_properties.find("w:numPr", NS)
                    if current_style == "Compact" and numbering is not None:
                        paragraph_properties.remove(numbering)

        for run_properties in child.findall(".//w:rPr", NS):
            run_style = run_properties.find("w:rStyle", NS)
            if run_style is None:
                continue
            if run_style.get(f"{{{W}}}val") in RUN_STYLES_TO_REMOVE:
                run_properties.remove(run_style)

        for table_style in child.findall(".//w:tblStyle", NS):
            current_style = table_style.get(f"{{{W}}}val")
            replacement_style = TABLE_STYLE_REPLACEMENTS.get(current_style)
            if replacement_style is not None:
                table_style.set(f"{{{W}}}val", replacement_style)


def child_text(child: ET.Element) -> str:
    return text_of(child).strip()


def find_child_index(body: ET.Element, startswith: str) -> int:
    for index, child in enumerate(list(body)):
        if child.tag == f"{{{W}}}sectPr":
            continue
        if child_text(child).startswith(startswith):
            return index
    raise ValueError(f"Could not find body child starting with {startswith!r}")


def read_document_xml(path: Path) -> ET.Element:
    with zipfile.ZipFile(path) as package:
        return ET.fromstring(package.read("word/document.xml"))


def build_document_xml() -> bytes:
    template_root = read_document_xml(TEMPLATE_DOCX)
    content_root = read_document_xml(CONTENT_DOCX)

    template_body = template_root.find("w:body", NS)
    content_body = content_root.find("w:body", NS)
    if template_body is None or content_body is None:
        raise RuntimeError("Missing document body")

    template_children = list(template_body)
    content_children = list(content_body)

    template_toc_index = find_child_index(template_body, "MỤC LỤC")
    content_toc_index = find_child_index(content_body, "MỤC LỤC")

    front_children = [copy.deepcopy(child) for child in template_children[:template_toc_index]]
    patch_frontmatter_text(front_children)

    content_tail = [
        copy.deepcopy(child)
        for child in content_children[content_toc_index:]
        if child.tag != f"{{{W}}}sectPr"
    ]
    normalize_content_styles(content_tail)
    final_section = copy.deepcopy(template_children[-1])
    if final_section.tag != f"{{{W}}}sectPr":
        raise RuntimeError("Template final child is not sectPr")

    for child in list(template_body):
        template_body.remove(child)
    for child in front_children + content_tail + [final_section]:
        template_body.append(child)

    document_xml = ET.tostring(template_root, encoding="utf-8", xml_declaration=True)
    validate_document_text(document_xml)
    return document_xml


def validate_document_text(document_xml: bytes) -> None:
    text = document_xml.decode("utf-8")
    forbidden_hits = sorted(item for item in FORBIDDEN_TEXT if item in text)
    if forbidden_hits:
        raise RuntimeError(f"Forbidden template text remains: {', '.join(forbidden_hits)}")

    missing = sorted(item for item in REQUIRED_TEXT if item not in text)
    if missing:
        raise RuntimeError(f"Required replacement text missing: {', '.join(missing)}")


def set_core_text(root: ET.Element, path: str, text: str) -> None:
    element = root.find(path, CORE_NS)
    if element is not None:
        element.text = text


def patch_core_properties(core_xml: bytes) -> bytes:
    root = ET.fromstring(core_xml)
    timestamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    set_core_text(root, "dc:creator", "Nhóm 11 - EC201.Q22")
    set_core_text(root, "cp:lastModifiedBy", "Đan Nguyễn Nguyên Chương")
    set_core_text(root, "cp:revision", "1")
    set_core_text(root, "dcterms:created", timestamp)
    set_core_text(root, "dcterms:modified", timestamp)

    for path in ("dcterms:created", "dcterms:modified"):
        element = root.find(path, CORE_NS)
        if element is not None:
            element.set(f"{{{CORE_NS['xsi']}}}type", "dcterms:W3CDTF")

    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def patch_xml_text(xml: bytes) -> bytes:
    text = xml.decode("utf-8")
    for old, new in XML_TEXT_REPLACEMENTS.items():
        text = text.replace(old, new)
    return text.encode("utf-8")


def validate_output_part(name: str, data: bytes) -> None:
    if not name.endswith(".xml") and not name.endswith(".rels"):
        return
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return

    forbidden_hits = sorted(item for item in FORBIDDEN_TEXT if item in text)
    if forbidden_hits:
        raise RuntimeError(f"Forbidden text remains in {name}: {', '.join(forbidden_hits)}")


def write_docx(document_xml: bytes) -> None:
    OUTPUT_DOCX.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(TEMPLATE_DOCX) as source, zipfile.ZipFile(
        OUTPUT_DOCX, "w", compression=zipfile.ZIP_DEFLATED
    ) as target:
        for item in source.infolist():
            if item.filename == "word/document.xml":
                data = document_xml
            elif item.filename == "docProps/core.xml":
                data = patch_core_properties(source.read(item.filename))
            elif item.filename in {"word/footer1.xml", "word/footer2.xml"}:
                data = patch_xml_text(source.read(item.filename))
            else:
                data = source.read(item.filename)
            validate_output_part(item.filename, data)
            target.writestr(item, data)


def main() -> None:
    write_docx(build_document_xml())
    print(f"Built {OUTPUT_DOCX.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
