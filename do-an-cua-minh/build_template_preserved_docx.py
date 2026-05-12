from __future__ import annotations

import copy
import re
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

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "pic": "http://schemas.openxmlformats.org/drawingml/2006/picture",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "wp14": "http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing",
    "wps": "http://schemas.microsoft.com/office/word/2010/wordprocessingShape",
}
W = NS["w"]
A = NS["a"]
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
ET.register_namespace("aink", "http://schemas.microsoft.com/office/drawing/2016/ink")
ET.register_namespace("am3d", "http://schemas.microsoft.com/office/drawing/2017/model3d")
ET.register_namespace("o", "urn:schemas-microsoft-com:office:office")
ET.register_namespace("oel", "http://schemas.microsoft.com/office/2019/extlst")
ET.register_namespace("r", "http://schemas.openxmlformats.org/officeDocument/2006/relationships")
ET.register_namespace("m", "http://schemas.openxmlformats.org/officeDocument/2006/math")
ET.register_namespace("v", "urn:schemas-microsoft-com:vml")
ET.register_namespace("wp14", "http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing")
ET.register_namespace("wp", "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing")
ET.register_namespace("w10", "urn:schemas-microsoft-com:office:word")
ET.register_namespace("w14", "http://schemas.microsoft.com/office/word/2010/wordml")
ET.register_namespace("w15", "http://schemas.microsoft.com/office/word/2012/wordml")
ET.register_namespace("w16cex", "http://schemas.microsoft.com/office/word/2018/wordml/cex")
ET.register_namespace("w16cid", "http://schemas.microsoft.com/office/word/2016/wordml/cid")
ET.register_namespace("w16", "http://schemas.microsoft.com/office/word/2018/wordml")
ET.register_namespace("w16du", "http://schemas.microsoft.com/office/word/2023/wordml/word16du")
ET.register_namespace("w16sdtdh", "http://schemas.microsoft.com/office/word/2020/wordml/sdtdatahash")
ET.register_namespace("w16sdtfl", "http://schemas.microsoft.com/office/word/2024/wordml/sdtformatlock")
ET.register_namespace("w16se", "http://schemas.microsoft.com/office/word/2015/wordml/symex")
ET.register_namespace("wpg", "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup")
ET.register_namespace("wpi", "http://schemas.microsoft.com/office/word/2010/wordprocessingInk")
ET.register_namespace("wne", "http://schemas.microsoft.com/office/word/2006/wordml")
ET.register_namespace("wps", "http://schemas.microsoft.com/office/word/2010/wordprocessingShape")
ET.register_namespace("a", "http://schemas.openxmlformats.org/drawingml/2006/main")
ET.register_namespace("pic", "http://schemas.openxmlformats.org/drawingml/2006/picture")
ET.register_namespace("cp", "http://schemas.openxmlformats.org/package/2006/metadata/core-properties")
ET.register_namespace("dc", "http://purl.org/dc/elements/1.1/")
ET.register_namespace("dcterms", "http://purl.org/dc/terms/")
ET.register_namespace("dcmitype", "http://purl.org/dc/dcmitype/")
ET.register_namespace("xsi", "http://www.w3.org/2001/XMLSchema-instance")


ROOT_NAMESPACE_DECLARATIONS = {
    "wpc": "http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas",
    "cx": "http://schemas.microsoft.com/office/drawing/2014/chartex",
    "cx1": "http://schemas.microsoft.com/office/drawing/2015/9/8/chartex",
    "cx2": "http://schemas.microsoft.com/office/drawing/2015/10/21/chartex",
    "cx3": "http://schemas.microsoft.com/office/drawing/2016/5/9/8/chartex",
    "cx4": "http://schemas.microsoft.com/office/drawing/2016/5/10/21/chartex",
    "cx5": "http://schemas.microsoft.com/office/drawing/2016/5/11/11/chartex",
    "cx6": "http://schemas.microsoft.com/office/drawing/2016/5/12/9/chartex",
    "cx7": "http://schemas.microsoft.com/office/drawing/2016/5/13/3/chartex",
    "cx8": "http://schemas.microsoft.com/office/drawing/2016/5/14/5/chartex",
    "aink": "http://schemas.microsoft.com/office/drawing/2016/ink",
    "am3d": "http://schemas.microsoft.com/office/drawing/2017/model3d",
    "oel": "http://schemas.microsoft.com/office/2019/extlst",
    "w15": "http://schemas.microsoft.com/office/word/2012/wordml",
    "w16": "http://schemas.microsoft.com/office/word/2018/wordml",
    "w16cex": "http://schemas.microsoft.com/office/word/2018/wordml/cex",
    "w16cid": "http://schemas.microsoft.com/office/word/2016/wordml/cid",
    "w16du": "http://schemas.microsoft.com/office/word/2023/wordml/word16du",
    "w16sdtdh": "http://schemas.microsoft.com/office/word/2020/wordml/sdtdatahash",
    "w16sdtfl": "http://schemas.microsoft.com/office/word/2024/wordml/sdtformatlock",
    "w16se": "http://schemas.microsoft.com/office/word/2015/wordml/symex",
    "wpi": "http://schemas.microsoft.com/office/word/2010/wordprocessingInk",
    "wne": "http://schemas.microsoft.com/office/word/2006/wordml",
}


TOPIC_TITLE = (
    "Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, "
    "giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu"
)
REPORT_TYPE = "BÁO CÁO GIỮA KỲ"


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
    "Template chat/call",
}

REQUIRED_TEXT = {
    "Nhóm 11 - lớp EC201.Q22",
    "Lý Đoàn Duy Khánh",
    "Đan Nguyễn Nguyên Chương",
    "24520007",
    "FPT Long Châu",
}

TOC_ENTRIES = [
    ("LỜI CẢM ƠN", "2"),
    ("NHẬN XÉT CỦA GIẢNG VIÊN", "3"),
    ("DANH MỤC TỪ VIẾT TẮT", "5"),
    ("DANH MỤC HÌNH ẢNH VÀ BẢNG BIỂU", "6"),
    ("CHƯƠNG 1: TỔNG QUAN VỀ DOANH NGHIỆP", "7"),
    ("CHƯƠNG 2: LÝ DO CHỌN ĐỀ TÀI", "10"),
    ("CHƯƠNG 3: MỤC TIÊU ĐỀ TÀI", "13"),
    ("CHƯƠNG 4: PHƯƠNG PHÁP NGHIÊN CỨU", "15"),
    ("CHƯƠNG 5: CƠ SỞ LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN", "19"),
    ("CHƯƠNG 6: BUSINESS PROCESS LANDSCAPE CỦA FPT LONG CHÂU", "25"),
    ("CHƯƠNG 7: PHÂN TÍCH CHI TIẾT CORE PROCESS GROUP ĐƯỢC CHỌN", "32"),
    ("CHƯƠNG 8: TRIỂN KHAI MÔ PHỎNG BPMS BẰNG CAMUNDA PLATFORM 7", "54"),
    ("CHƯƠNG 9: KẾT LUẬN, HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN", "59"),
    ("TÀI LIỆU THAM KHẢO", "61"),
]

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


def set_paragraph_font_size(paragraph: ET.Element, half_points: str) -> None:
    for run_properties in paragraph.findall(".//w:rPr", NS):
        size = run_properties.find("w:sz", NS)
        if size is not None:
            size.set(f"{{{W}}}val", half_points)
        complex_size = run_properties.find("w:szCs", NS)
        if complex_size is not None:
            complex_size.set(f"{{{W}}}val", half_points)


def allow_shape_text_autofit(element: ET.Element) -> None:
    for body_properties in element.findall(".//wps:bodyPr", NS):
        for no_autofit in body_properties.findall("a:noAutofit", NS):
            body_properties.remove(no_autofit)
        if body_properties.find("a:normAutofit", NS) is None:
            autofit = ET.SubElement(body_properties, f"{{{A}}}normAutofit")
            autofit.set("fontScale", "85000")
            autofit.set("lnSpcReduction", "20000")


def fit_cover_title_boxes(front_children: list[ET.Element]) -> None:
    for child in front_children:
        if TOPIC_TITLE not in text_of(child):
            continue
        allow_shape_text_autofit(child)
        for _, paragraph in iter_paragraphs_with_parent(child):
            if text_of(paragraph).strip() == TOPIC_TITLE:
                set_paragraph_font_size(paragraph, "32")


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
    fit_cover_title_boxes(front_children)


def normalize_content_styles(content_children: list[ET.Element]) -> None:
    for child in content_children:
        tables = []
        if child.tag == f"{{{W}}}tbl":
            tables.append(child)
        tables.extend(child.findall(".//w:tbl", NS))

        for table in tables:
            for paragraph_properties in table.findall(".//w:pPr", NS):
                numbering = paragraph_properties.find("w:numPr", NS)
                if numbering is not None:
                    paragraph_properties.remove(numbering)
                paragraph_style = paragraph_properties.find("w:pStyle", NS)
                if paragraph_style is not None:
                    paragraph_style.set(f"{{{W}}}val", "BT")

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


def find_heading_child_index(body: ET.Element, startswith: str) -> int:
    for index, child in enumerate(list(body)):
        if child.tag == f"{{{W}}}sectPr":
            continue
        if child_text(child).startswith(startswith):
            paragraph_style = child.find("w:pPr/w:pStyle", NS)
            if paragraph_style is not None and paragraph_style.get(f"{{{W}}}val") == "Heading1":
                return index
    raise ValueError(f"Could not find heading body child starting with {startswith!r}")


def make_page_break() -> ET.Element:
    return ET.fromstring(
        f"""
        <w:p xmlns:w="{W}">
          <w:r><w:br w:type="page"/></w:r>
        </w:p>
        """
    )


def make_run(text: str, *, add_tab: bool = False) -> ET.Element:
    run = ET.Element(f"{{{W}}}r")
    run_properties = ET.SubElement(run, f"{{{W}}}rPr")
    fonts = ET.SubElement(run_properties, f"{{{W}}}rFonts")
    fonts.set(f"{{{W}}}ascii", "Times New Roman")
    fonts.set(f"{{{W}}}eastAsia", "Times New Roman")
    fonts.set(f"{{{W}}}hAnsi", "Times New Roman")
    fonts.set(f"{{{W}}}cs", "Times New Roman")
    ET.SubElement(run_properties, f"{{{W}}}b")
    ET.SubElement(run_properties, f"{{{W}}}bCs")
    color = ET.SubElement(run_properties, f"{{{W}}}color")
    color.set(f"{{{W}}}val", "000000")
    size = ET.SubElement(run_properties, f"{{{W}}}sz")
    size.set(f"{{{W}}}val", "28")
    complex_size = ET.SubElement(run_properties, f"{{{W}}}szCs")
    complex_size.set(f"{{{W}}}val", "28")
    if add_tab:
        ET.SubElement(run, f"{{{W}}}tab")
    text_node = ET.SubElement(run, f"{{{W}}}t")
    text_node.text = text
    return run


def make_field_char(field_type: str) -> ET.Element:
    run = ET.Element(f"{{{W}}}r")
    field_char = ET.SubElement(run, f"{{{W}}}fldChar")
    field_char.set(f"{{{W}}}fldCharType", field_type)
    if field_type == "begin":
        field_char.set(f"{{{W}}}dirty", "true")
    return run


def make_instruction_run(instruction: str) -> ET.Element:
    run = ET.Element(f"{{{W}}}r")
    instruction_text = ET.SubElement(run, f"{{{W}}}instrText")
    instruction_text.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    instruction_text.text = instruction
    return run


def make_cover_background_run() -> ET.Element:
    return ET.fromstring(
        f"""
        <w:r xmlns:w="{W}"
             xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
             xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing"
             xmlns:a="{A}"
             xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
          <w:drawing>
            <wp:anchor distT="0" distB="0" distL="0" distR="0"
                       simplePos="0" relativeHeight="251658240"
                       behindDoc="1" locked="0" layoutInCell="1"
                       hidden="0" allowOverlap="1"
                       wp14:anchorId="31B1C46A" wp14:editId="0BC8F3A6">
              <wp:simplePos x="0" y="0"/>
              <wp:positionH relativeFrom="margin">
                <wp:posOffset>-180974</wp:posOffset>
              </wp:positionH>
              <wp:positionV relativeFrom="margin">
                <wp:posOffset>-614679</wp:posOffset>
              </wp:positionV>
              <wp:extent cx="6249035" cy="9205595"/>
              <wp:effectExtent l="0" t="0" r="0" b="0"/>
              <wp:wrapNone/>
              <wp:docPr id="28" name="cover-background.png"/>
              <wp:cNvGraphicFramePr/>
              <a:graphic>
                <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
                  <pic:pic>
                    <pic:nvPicPr>
                      <pic:cNvPr id="28" name="cover-background.png"/>
                      <pic:cNvPicPr preferRelativeResize="0"/>
                    </pic:nvPicPr>
                    <pic:blipFill>
                      <a:blip r:embed="rId8"/>
                      <a:srcRect/>
                      <a:stretch><a:fillRect/></a:stretch>
                    </pic:blipFill>
                    <pic:spPr>
                      <a:xfrm>
                        <a:off x="0" y="0"/>
                        <a:ext cx="6249035" cy="9205595"/>
                      </a:xfrm>
                      <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
                      <a:ln/>
                    </pic:spPr>
                  </pic:pic>
                </a:graphicData>
              </a:graphic>
            </wp:anchor>
          </w:drawing>
        </w:r>
        """
    )


def make_toc_entry(title: str, page_number: str) -> ET.Element:
    paragraph = ET.Element(f"{{{W}}}p")
    paragraph_properties = ET.SubElement(paragraph, f"{{{W}}}pPr")
    ET.SubElement(paragraph_properties, f"{{{W}}}widowControl").set(f"{{{W}}}val", "0")
    tabs = ET.SubElement(paragraph_properties, f"{{{W}}}tabs")
    tab = ET.SubElement(tabs, f"{{{W}}}tab")
    tab.set(f"{{{W}}}val", "right")
    tab.set(f"{{{W}}}leader", "dot")
    tab.set(f"{{{W}}}pos", "12000")
    spacing = ET.SubElement(paragraph_properties, f"{{{W}}}spacing")
    spacing.set(f"{{{W}}}before", "60")
    spacing.set(f"{{{W}}}after", "0")
    spacing.set(f"{{{W}}}line", "360")
    spacing.set(f"{{{W}}}lineRule", "auto")

    paragraph.append(make_run(title))
    paragraph.append(make_run(page_number, add_tab=True))
    return paragraph


def make_toc_entries() -> list[ET.Element]:
    entries = [make_toc_entry(title, page_number) for title, page_number in TOC_ENTRIES]
    if not entries:
        return entries
    entries[0].insert(0, make_field_char("begin"))
    entries[0].insert(1, make_instruction_run('TOC \\o "1-3" \\h \\z \\u'))
    entries[0].insert(2, make_field_char("separate"))
    entries[-1].append(make_field_char("end"))
    return entries


def ensure_child(parent: ET.Element, tag: str, first: bool = False) -> ET.Element:
    child = parent.find(tag, NS)
    if child is None:
        child = ET.Element(f"{{{W}}}{tag.split(':', 1)[1]}")
        if first:
            parent.insert(0, child)
        else:
            parent.append(child)
    return child


def ensure_paragraph_properties(paragraph: ET.Element) -> ET.Element:
    properties = paragraph.find("w:pPr", NS)
    if properties is None:
        properties = ET.Element(f"{{{W}}}pPr")
        paragraph.insert(0, properties)
    return properties


def set_child_attr(parent: ET.Element, child_name: str, **attributes: str) -> ET.Element:
    child = ensure_child(parent, f"w:{child_name}")
    for key, value in attributes.items():
        child.set(f"{{{W}}}{key}", value)
    return child


def remove_child(parent: ET.Element, child_name: str) -> None:
    child = parent.find(f"w:{child_name}", NS)
    if child is not None:
        parent.remove(child)


def set_paragraph_alignment(paragraph: ET.Element, value: str) -> None:
    set_child_attr(ensure_paragraph_properties(paragraph), "jc", val=value)


def set_paragraph_spacing(
    paragraph: ET.Element,
    *,
    before: str = "0",
    after: str = "0",
    line: str = "360",
    line_rule: str = "auto",
) -> None:
    set_child_attr(
        ensure_paragraph_properties(paragraph),
        "spacing",
        before=before,
        after=after,
        line=line,
        lineRule=line_rule,
    )


def set_paragraph_indent(paragraph: ET.Element, **attributes: str) -> None:
    properties = ensure_paragraph_properties(paragraph)
    if attributes:
        set_child_attr(properties, "ind", **attributes)
    else:
        remove_child(properties, "ind")


def set_page_break_before(paragraph: ET.Element) -> None:
    ensure_child(ensure_paragraph_properties(paragraph), "w:pageBreakBefore", first=True)


def set_keep_next(paragraph: ET.Element) -> None:
    ensure_child(ensure_paragraph_properties(paragraph), "w:keepNext", first=True)


def set_run_format(paragraph: ET.Element, *, size: str = "26", bold: bool | None = None) -> None:
    for run in paragraph.findall("w:r", NS):
        run_properties = run.find("w:rPr", NS)
        if run_properties is None:
            run_properties = ET.Element(f"{{{W}}}rPr")
            run.insert(0, run_properties)
        run_style = run_properties.find("w:rStyle", NS)
        if run_style is not None and run_style.get(f"{{{W}}}val") in RUN_STYLES_TO_REMOVE:
            run_properties.remove(run_style)
        fonts = run_properties.find("w:rFonts", NS)
        if fonts is None:
            fonts = ET.Element(f"{{{W}}}rFonts")
            run_properties.insert(0, fonts)
        for key in ("ascii", "eastAsia", "hAnsi", "cs"):
            fonts.set(f"{{{W}}}{key}", "Times New Roman")

        set_child_attr(run_properties, "sz", val=size)
        set_child_attr(run_properties, "szCs", val=size)

        if bold is True:
            ensure_child(run_properties, "w:b", first=True)
            ensure_child(run_properties, "w:bCs", first=True)
        elif bold is False:
            remove_child(run_properties, "b")
            remove_child(run_properties, "bCs")


def style_id(paragraph: ET.Element) -> str:
    paragraph_style = paragraph.find("w:pPr/w:pStyle", NS)
    if paragraph_style is None:
        return ""
    return paragraph_style.get(f"{{{W}}}val", "")


def normalize_heading_text(paragraph: ET.Element) -> None:
    text = text_of(paragraph).strip()
    if not text:
        return
    replacements = {
        "Lời cảm ơn": "LỜI CẢM ƠN",
        "Nhận xét của giảng viên": "NHẬN XÉT CỦA GIẢNG VIÊN",
        "Chương 9: Kết Luận, Hạn Chế Và Hướng Phát Triển": "CHƯƠNG 9: KẾT LUẬN, HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN",
        "Tài liệu tham khảo": "TÀI LIỆU THAM KHẢO",
    }
    normalized = replacements.get(text)
    if normalized is None and (text.startswith("CHƯƠNG") or text.startswith("DANH MỤC")):
        normalized = text.upper()
    if normalized is not None:
        set_paragraph_text(paragraph, normalized)


def clean_table_formatting(table: ET.Element) -> None:
    table_properties = table.find("w:tblPr", NS)
    if table_properties is None:
        table_properties = ET.Element(f"{{{W}}}tblPr")
        table.insert(0, table_properties)

    table_style = table_properties.find("w:tblStyle", NS)
    if table_style is not None:
        replacement_style = TABLE_STYLE_REPLACEMENTS.get(table_style.get(f"{{{W}}}val"))
        if replacement_style is not None:
            table_style.set(f"{{{W}}}val", replacement_style)

    table_width = table_properties.find("w:tblW", NS)
    if table_width is None:
        table_width = ET.Element(f"{{{W}}}tblW")
        table_properties.insert(0, table_width)
    table_width.set(f"{{{W}}}type", "pct")
    table_width.set(f"{{{W}}}w", "5000")

    layout = table_properties.find("w:tblLayout", NS)
    if layout is None:
        layout = ET.SubElement(table_properties, f"{{{W}}}tblLayout")
    layout.set(f"{{{W}}}type", "autofit")

    for paragraph in table.findall(".//w:p", NS):
        paragraph_properties = ensure_paragraph_properties(paragraph)
        numbering = paragraph_properties.find("w:numPr", NS)
        if numbering is not None:
            paragraph_properties.remove(numbering)
        paragraph_style = paragraph_properties.find("w:pStyle", NS)
        if paragraph_style is not None:
            paragraph_style.set(f"{{{W}}}val", "BT")
        set_paragraph_alignment(paragraph, "left")
        set_paragraph_spacing(paragraph, before="0", after="0", line="276")
        set_paragraph_indent(paragraph)
        set_run_format(paragraph, size="24")


def apply_clean_report_layout(body: ET.Element) -> None:
    before_first_heading = True
    for child in list(body):
        if child.tag == f"{{{W}}}tbl":
            clean_table_formatting(child)
            continue
        if child.tag != f"{{{W}}}p":
            continue

        text = child_text(child)
        current_style = style_id(child)
        if current_style == "Heading1":
            before_first_heading = False
            normalize_heading_text(child)
            set_page_break_before(child)
            set_keep_next(child)
            set_paragraph_alignment(child, "center")
            set_paragraph_spacing(child, before="0", after="160", line="276")
            set_paragraph_indent(child)
            set_run_format(child, size="28", bold=True)
            continue

        if current_style == "Heading2":
            set_keep_next(child)
            set_paragraph_alignment(child, "left")
            set_paragraph_spacing(child, before="160", after="80", line="276")
            set_paragraph_indent(child)
            set_run_format(child, size="26", bold=True)
            continue

        if current_style == "Heading3":
            set_keep_next(child)
            set_paragraph_alignment(child, "left")
            set_paragraph_spacing(child, before="120", after="60", line="276")
            set_paragraph_indent(child)
            set_run_format(child, size="26", bold=True)
            continue

        paragraph_properties = ensure_paragraph_properties(child)
        if before_first_heading:
            set_paragraph_alignment(child, "center")
            set_paragraph_spacing(child, before="0", after="120", line="276")
            set_paragraph_indent(child)
            set_run_format(child, size="26", bold=text.isupper() or text in {REPORT_TYPE, "ĐỀ TÀI", "Doanh nghiệp"})
            continue

        if paragraph_properties.find("w:numPr", NS) is not None:
            set_paragraph_alignment(child, "both")
            set_paragraph_spacing(child, before="0", after="40", line="276")
            set_run_format(child, size="26")
            continue

        if text in {"Nhóm sinh viên thực hiện", "Nhóm 11 - lớp EC201.Q22"}:
            set_paragraph_alignment(child, "right")
            set_paragraph_spacing(child, before="0", after="80", line="276")
            set_paragraph_indent(child)
            set_run_format(child, size="26")
            continue

        set_paragraph_alignment(child, "both")
        set_paragraph_spacing(child, before="0", after="80", line="360")
        set_paragraph_indent(child, firstLine="567")
        set_run_format(child, size="26")


def patch_section_properties(body: ET.Element) -> None:
    section = body.find("w:sectPr", NS)
    if section is None:
        section = ET.SubElement(body, f"{{{W}}}sectPr")
    page_size = section.find("w:pgSz", NS)
    if page_size is None:
        page_size = ET.SubElement(section, f"{{{W}}}pgSz")
    page_size.set(f"{{{W}}}w", "11906")
    page_size.set(f"{{{W}}}h", "16838")

    margin = section.find("w:pgMar", NS)
    if margin is None:
        margin = ET.SubElement(section, f"{{{W}}}pgMar")
    margin.set(f"{{{W}}}top", "1418")
    margin.set(f"{{{W}}}right", "1134")
    margin.set(f"{{{W}}}bottom", "1418")
    margin.set(f"{{{W}}}left", "1800")
    margin.set(f"{{{W}}}header", "709")
    margin.set(f"{{{W}}}footer", "709")
    margin.set(f"{{{W}}}gutter", "0")

    if section.find("w:footerReference[@w:type='first']", NS) is not None:
        ensure_child(section, "w:titlePg")


def is_standalone_page_break(child: ET.Element) -> bool:
    if child.tag != f"{{{W}}}p":
        return False
    if text_of(child).strip():
        return False
    breaks = child.findall(".//w:br", NS)
    return any(break_node.get(f"{{{W}}}type") == "page" for break_node in breaks)


def replace_manual_toc(body: ET.Element) -> None:
    children = list(body)
    toc_index = find_heading_child_index(body, "MỤC LỤC")
    next_index = find_heading_child_index(body, "DANH MỤC TỪ VIẾT TẮT")
    for child in children[toc_index + 1 : next_index]:
        body.remove(child)
    insert_at = list(body).index(children[toc_index]) + 1
    for offset, entry in enumerate(make_toc_entries()):
        body.insert(insert_at + offset, entry)


def remove_standalone_page_breaks(body: ET.Element) -> None:
    for child in list(body):
        if is_standalone_page_break(child):
            body.remove(child)


def insert_cover_background(body: ET.Element) -> None:
    if body.find(".//wp:docPr[@name='cover-background.png']", NS) is not None:
        return
    first_paragraph = body.find("w:p", NS)
    if first_paragraph is None:
        return
    insert_at = 1 if first_paragraph.find("w:pPr", NS) is not None else 0
    first_paragraph.insert(insert_at, make_cover_background_run())


def read_document_xml(path: Path) -> ET.Element:
    with zipfile.ZipFile(path) as package:
        return ET.fromstring(package.read("word/document.xml"))


def restore_root_namespace_declarations(document_xml: bytes) -> bytes:
    text = document_xml.decode("utf-8")
    match = re.search(r"<w:document\b[^>]*>", text)
    if match is None:
        return document_xml

    tag = match.group(0)
    missing = [
        f'xmlns:{prefix}="{uri}"'
        for prefix, uri in ROOT_NAMESPACE_DECLARATIONS.items()
        if f"xmlns:{prefix}=" not in tag
    ]
    if not missing:
        return document_xml

    new_tag = tag.replace("<w:document", "<w:document " + " ".join(missing), 1)
    return (text[: match.start()] + new_tag + text[match.end() :]).encode("utf-8")


def build_document_xml() -> bytes:
    content_root = read_document_xml(CONTENT_DOCX)
    body = content_root.find("w:body", NS)
    if body is None:
        raise RuntimeError("Missing document body")

    normalize_content_styles(list(body))
    replace_manual_toc(body)
    remove_standalone_page_breaks(body)
    apply_clean_report_layout(body)
    patch_section_properties(body)
    insert_cover_background(body)

    document_xml = ET.tostring(content_root, encoding="utf-8", xml_declaration=True)
    validate_document_text(document_xml)
    return document_xml


def write_docx(document_xml: bytes) -> None:
    OUTPUT_DOCX.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(CONTENT_DOCX) as source, zipfile.ZipFile(
        OUTPUT_DOCX, "w", compression=zipfile.ZIP_DEFLATED
    ) as target:
        for item in source.infolist():
            if item.filename == "word/document.xml":
                data = document_xml
            elif item.filename == "docProps/core.xml":
                data = patch_core_properties(source.read(item.filename))
            elif item.filename == "word/settings.xml":
                data = patch_settings(source.read(item.filename))
            elif item.filename in {"word/footer1.xml", "word/footer2.xml"}:
                data = patch_xml_text(source.read(item.filename))
            else:
                data = source.read(item.filename)
            validate_output_part(item.filename, data)
            target.writestr(item, data)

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


def patch_settings(settings_xml: bytes) -> bytes:
    root = ET.fromstring(settings_xml)
    update_fields = root.find("w:updateFields", NS)
    if update_fields is None:
        update_fields = ET.Element(f"{{{W}}}updateFields")
        root.insert(0, update_fields)
    update_fields.set(f"{{{W}}}val", "true")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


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


def validate_package_integrity() -> None:
    with zipfile.ZipFile(OUTPUT_DOCX) as package:
        document_root = ET.fromstring(package.read("word/document.xml"))
        numbering_root = ET.fromstring(package.read("word/numbering.xml"))

    defined_num_ids = {
        numbering.get(f"{{{W}}}numId")
        for numbering in numbering_root.findall("w:num", NS)
        if numbering.get(f"{{{W}}}numId") is not None
    }
    used_num_ids = {
        num_id.get(f"{{{W}}}val")
        for num_id in document_root.findall(".//w:numPr/w:numId", NS)
        if num_id.get(f"{{{W}}}val") is not None
    }
    missing_num_ids = sorted(used_num_ids - defined_num_ids)
    if missing_num_ids:
        raise RuntimeError(f"Missing numbering definitions for numId: {', '.join(missing_num_ids)}")

    tracked_markup = (
        document_root.findall(".//w:ins", NS)
        + document_root.findall(".//w:del", NS)
        + document_root.findall(".//w:commentRangeStart", NS)
        + document_root.findall(".//w:commentRangeEnd", NS)
    )
    if tracked_markup:
        raise RuntimeError("Tracked changes or comment ranges remain in document.xml")

    table_numbering = document_root.findall(".//w:tbl//w:numPr", NS)
    if table_numbering:
        raise RuntimeError("Numbered-list formatting remains inside table cells")


def main() -> None:
    write_docx(build_document_xml())
    validate_package_integrity()
    print(f"Built {OUTPUT_DOCX.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
