from __future__ import annotations

import re
import shutil
import subprocess
import textwrap
import zipfile
from pathlib import Path

from pptx_template_layout import patch_pptx_layout


PROJECT_DIR = Path(__file__).resolve().parent
OUT_DIR = PROJECT_DIR / "deliverables"
BUILD_DIR = PROJECT_DIR / ".build"
REFERENCE_DOCX = PROJECT_DIR.parent / "tham-khao-cua-ban" / "Nhóm_7_Đồ_án_giữa_kỳ.docx"
REFERENCE_PPTX = (
    PROJECT_DIR.parent
    / "tham-khao-cua-ban"
    / "Bản sao của Techcombank Thiết kế Quy Trình Nghiệp Vụ Doanh nghiệp Nhóm 7.pptx"
)

GROUP_NAME = "Nhóm 11"
CLASS_NAME = "EC201.Q22"
INSTRUCTOR = "Lý Đoàn Duy Khánh"
STUDENTS = [("Đan Nguyễn Nguyên Chương", "24520007")]
COVER_DATE = "TP. Hồ Chí Minh, tháng 4 năm 2026"
REPORT_TYPE = "BÁO CÁO GIỮA KỲ"
TOPIC_TITLE = (
    "Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, "
    "giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu"
)

REPORT_FILES = [
    "08-ban-thao-report-chuong-1-2.md",
    "09-ban-thao-report-chuong-3-4.md",
    "10-ban-thao-report-chuong-5.md",
    "11-ban-thao-report-chuong-6.md",
    "12-ban-thao-report-chuong-7.md",
    "13-ban-thao-report-chuong-8.md",
]


def read_project_file(name: str) -> str:
    return (PROJECT_DIR / name).read_text(encoding="utf-8")


def clean_chapter(markdown: str) -> str:
    markdown = re.sub(r"^# .+?\n\n", "", markdown, count=1)
    markdown = re.sub(r"^Đề tài: .+?\n\n", "", markdown, flags=re.MULTILINE)
    markdown = re.sub(r"^Ghi chú: .+?\n\n", "", markdown, flags=re.MULTILINE)
    markdown = re.sub(
        r"\n## Tài Liệu Tham Khảo Cho Chương .+?\Z",
        "",
        markdown,
        flags=re.IGNORECASE | re.DOTALL,
    )
    markdown = re.sub(r"^## Chương", "# CHƯƠNG", markdown, flags=re.MULTILINE)
    markdown = re.sub(r"^### ", "## ", markdown, flags=re.MULTILINE)
    markdown = re.sub(r"^#### ", "### ", markdown, flags=re.MULTILINE)
    return markdown.strip()


def replace_section(markdown: str, heading: str, replacement: str, next_heading: str | None) -> str:
    start = markdown.index(heading)
    if next_heading is None:
        end = len(markdown)
    else:
        end = markdown.index(next_heading, start)
    return markdown[:start] + replacement.strip() + "\n\n" + markdown[end:]


def normalize_camunda_position(chapters: list[str]) -> list[str]:
    normalized = chapters[:]

    chapter_3_4 = normalized[1]
    old_para = (
        "Thứ sáu, đề tài xây dựng phương án triển khai thử trên WFMS/BPMS. "
        "Phương án chính là mô phỏng quy trình bằng Trello board để thể hiện trạng thái xử lý đơn hàng, "
        "người phụ trách, nhãn phân loại, checklist nghiệp vụ, rule tự động và các tình huống ngoại lệ như "
        "thiếu tồn kho, giao hàng không thành công hoặc phát sinh khiếu nại sau bán. Phương án mở rộng là sử dụng "
        "Camunda để thể hiện mô hình BPMN/DMN ở mức kỹ thuật cao hơn."
    )
    new_para = (
        "Thứ sáu, đề tài xây dựng phương án triển khai thử trên WFMS/BPMS. "
        "Phương án chính là mô phỏng quy trình bằng Camunda Platform 7 để thể hiện BPMN, DMN, user task, "
        "service task, gateway, process variables và các nhánh ngoại lệ. Trello hoặc Base.vn chỉ được xem là "
        "minh họa phụ nếu cần giải thích workflow board cho người nghe không quen BPMS."
    )
    chapter_3_4 = chapter_3_4.replace(old_para, new_para)

    new_45 = """
### 4.5. Mô phỏng quy trình trên WFMS/BPMS

Cuối cùng, đề tài mô phỏng quy trình bằng WFMS/BPMS để kiểm tra tính đầy đủ của mô hình nghiệp vụ. Công cụ chính được chọn là **Camunda Platform 7** vì hỗ trợ trực tiếp BPMN, DMN, generated task forms, process variables và việc chạy thử process instance. Việc chọn Camunda giúp nhóm chứng minh rằng quy trình không chỉ là mô tả văn bản hoặc board trạng thái, mà có thể được chuyển thành một mô hình có luồng thực thi, điểm rẽ nhánh và rule quyết định.

Trong mô phỏng, BPMN được dùng để thể hiện luồng end-to-end từ tiếp nhận yêu cầu mua thuốc, phân loại đơn, tư vấn dược sĩ, kiểm tra tồn kho, xác nhận thanh toán, soạn hàng, giao hàng hoặc nhận tại nhà thuốc, đến xử lý ngoại lệ sau bán. DMN được dùng để mô phỏng quyết định phân loại đơn hàng dựa trên các biến như có toa hay không, có SKU nghi Rx hay không, khách có cần tư vấn hay không, tình trạng tồn kho và hình thức nhận hàng.

Các case demo được thiết kế để kiểm tra cả luồng chuẩn và luồng ngoại lệ. Case `LC-001` thể hiện đơn OTC thuần, đủ tồn, giao tận nơi và hoàn tất thành công. Case `LC-004` thể hiện ngoại lệ thiếu tồn kho hoặc cần điều phối lại điểm xử lý. Case `LC-005` thể hiện giao hàng thất bại hoặc khách từ chối nhận, từ đó tạo ticket CSKH/sau bán.

Trello hoặc Base.vn có thể được dùng như minh họa phụ nếu cần trình bày trực quan các trạng thái công việc. Tuy nhiên, trong bản nộp này, Camunda vẫn là công cụ mô phỏng BPMS chính vì phù hợp hơn với yêu cầu BPMN/DMN và tự động hóa quy trình.
"""
    chapter_3_4 = replace_section(chapter_3_4, "## 4.5. Mô phỏng quy trình trên WFMS/BPMS", new_45, None)
    normalized[1] = chapter_3_4

    chapter_5 = normalized[2]
    new_55 = """
### 5.5. WFMS/BPMS và Automation

Workflow Management System, viết tắt là WFMS, là hệ thống hỗ trợ quản lý luồng công việc, trạng thái xử lý, phân công người phụ trách và theo dõi tiến độ. Business Process Management System, viết tắt là BPMS, có phạm vi rộng hơn, thường hỗ trợ mô hình hóa, thực thi, giám sát và tối ưu hóa quy trình nghiệp vụ. Trong báo cáo này, Trello và Base.vn được xem là công cụ phù hợp để minh họa workflow/trạng thái công việc, còn Camunda Platform 7 được chọn làm công cụ BPMS chính vì hỗ trợ BPMN/DMN ở mức mô phỏng thực thi.

Với Camunda, quy trình order-to-delivery có thể được biểu diễn bằng BPMN, trong đó các bước con người xử lý được thể hiện bằng user task, các bước hệ thống được thể hiện bằng service task, còn các điểm rẽ nhánh được thể hiện bằng gateway. Những quyết định lặp lại như phân loại đơn OTC/Rx hoặc nhận diện ngoại lệ tồn kho có thể được tách sang DMN. Cách tách này giúp mô hình dễ đọc hơn, đồng thời làm rõ điểm nào là luồng công việc và điểm nào là luật nghiệp vụ.

Automation trong BPMS có thể giúp giảm thao tác thủ công và bảo đảm trạng thái được cập nhật nhất quán. Ví dụ, business rule task có thể tự động phân loại đơn cần dược sĩ hoặc đơn OTC thuần; gateway có thể tự động chuyển nhánh theo `stockStatus`, `paymentStatus` hoặc `deliveryResult`; service task có thể mô phỏng tạo vận đơn, gửi thông báo sau bán hoặc mở ticket CSKH.

Trello/Base.vn vẫn có giá trị nếu nhóm cần minh họa nhanh cho người xem bằng board trạng thái. Mỗi thẻ có thể đại diện cho một đơn hàng, các cột thể hiện các trạng thái như mới tiếp nhận, chờ tư vấn, chờ tồn kho, đang giao, hoàn tất hoặc ticket sau bán. Tuy nhiên, các công cụ này không thay thế phần Camunda trong bản nộp vì không thể hiện đầy đủ BPMN, DMN, process variables và instance chạy thử.

Đối với Long Châu, automation không nên được hiểu là thay thế hoàn toàn vai trò con người. Trong lĩnh vực dược phẩm, dược sĩ vẫn giữ vai trò quan trọng ở các bước cần tư vấn, xác nhận thông tin và xử lý tình huống nhạy cảm. Automation phù hợp hơn với các tác vụ có tính lặp lại như phân loại ban đầu, cập nhật trạng thái, nhắc việc, định tuyến ngoại lệ và tạo ticket sau bán.
"""
    chapter_5 = replace_section(chapter_5, "## 5.5. WFMS/BPMS và Automation", new_55, "## 5.6. Doanh nghiệp và quy trình tương tự")
    normalized[2] = chapter_5

    chapter_7 = normalized[4].replace(
        "Khi triển khai trên WFMS/BPMS để demo, nhóm có thể dùng các trạng thái chính làm cột công việc: `Mới tiếp nhận`, `Chờ phân loại`, `Chờ tư vấn`, `Chờ tồn kho`, `Chờ thanh toán`, `Đang soạn hàng`, `Chờ bàn giao`, `Đang giao/Sẵn sàng nhận`, `Hoàn tất`, `Ticket sau bán`. Một số điểm tự động hóa có thể mô phỏng bằng rule, checklist hoặc trigger, ví dụ tự động gắn cờ đơn cần dược sĩ, tự động chuyển trạng thái sau thanh toán, tự động tạo ticket khi khách đánh giá thấp hoặc giao thất bại nhiều lần.",
        "Khi triển khai trên WFMS/BPMS để demo, nhóm dùng Camunda Platform 7 làm mô hình chính. Các trạng thái như `Mới tiếp nhận`, `Chờ phân loại`, `Chờ tư vấn`, `Chờ tồn kho`, `Chờ thanh toán`, `Đang soạn hàng`, `Đang giao/Sẵn sàng nhận`, `Hoàn tất` và `Ticket sau bán` được chuyển thành task, gateway và process variables trong BPMN. Một số điểm tự động hóa được mô phỏng bằng DMN, gateway và service task, ví dụ tự động phân loại đơn cần dược sĩ, tự động rẽ nhánh theo tồn kho/thanh toán/giao hàng, và tự động mở ticket khi có ngoại lệ sau bán.",
    )
    normalized[4] = chapter_7

    return normalized


def build_report() -> str:
    chapters = [clean_chapter(read_project_file(name)) for name in REPORT_FILES]
    chapters = normalize_camunda_position(chapters)

    front_matter = """
**ĐẠI HỌC QUỐC GIA TP.HỒ CHÍ MINH**

**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN**

**KHOA HỆ THỐNG THÔNG TIN**

![](.build/media/image2.png){width="3.234027777777778in" height="1.5104166666666667in"}

Giảng viên hướng dẫn: Lý Đoàn Duy Khánh

Sinh viên thực hiện:

Đan Nguyễn Nguyên Chương 24520007

**TP. Hồ Chí Minh, tháng 4 năm 2026**

**BÁO CÁO GIỮA KỲ**

**Phân tích thiết kế quy trình nghiệp vụ**

**Doanh nghiệp**

**ĐỀ TÀI**

**Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Lời cảm ơn

Trước tiên, chúng em xin gửi lời cảm ơn sâu sắc đến các thầy cô giảng viên của trường Đại học Công nghệ Thông tin, đặc biệt là các thầy cô trong khoa Hệ thống thông tin, đã truyền đạt kiến thức và rèn luyện tư duy cho chúng em trong suốt quá trình học tập, giúp chúng em có đủ nền tảng để thực hiện đồ án này.

Chúng em xin bày tỏ lòng biết ơn chân thành và sâu sắc đến thầy Lý Đoàn Duy Khánh, giảng viên môn Phân tích Thiết kế Quy trình nghiệp vụ Doanh nghiệp. Thầy đã tận tình chỉ bảo, đóng góp nhiều ý kiến quý báu giúp chúng em hoàn thành bài báo cáo đồ án này một cách tốt nhất.

Trong suốt học kỳ qua, khi thực hiện đề tài, chúng em đã áp dụng những kiến thức đã học, đồng thời không ngừng tìm tòi và học hỏi thêm nhiều điều mới mẻ để hoàn thành đồ án. Chúng em đã ấp ủ nhiều ý tưởng với mong muốn tạo nên một sản phẩm có chất lượng và dấu ấn riêng. Tuy nhiên, do hạn chế về nguồn lực và thời gian, không thể tránh khỏi những thiếu sót và sai lầm trong quá trình thực hiện. Vì vậy, chúng em rất mong nhận được những ý kiến đóng góp từ các thầy cô và các bạn để có thể cải thiện, hoàn thiện kiến thức cũng như kỹ năng của mình trong môn học này. Điều đó sẽ là nền tảng quan trọng để chúng em chuẩn bị tốt hơn cho các dự án mới.

Cuối cùng, chúng em xin chân thành cảm ơn!

Thành phố Hồ Chí Minh, tháng 4 năm 2026

> Nhóm sinh viên thực hiện
>
> Nhóm 11 - lớp EC201.Q22

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Nhận xét của giảng viên

**........................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................**

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# MỤC LỤC

**LỜI CẢM ƠN**

**NHẬN XÉT CỦA GIẢNG VIÊN**

**DANH MỤC TỪ VIẾT TẮT**

**DANH MỤC HÌNH ẢNH VÀ BẢNG BIỂU**

**CHƯƠNG 1: TỔNG QUAN VỀ DOANH NGHIỆP**

**CHƯƠNG 2: LÝ DO CHỌN ĐỀ TÀI**

**CHƯƠNG 3: MỤC TIÊU ĐỀ TÀI**

**CHƯƠNG 4: PHƯƠNG PHÁP NGHIÊN CỨU**

**CHƯƠNG 5: CƠ SỞ LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN**

**CHƯƠNG 6: BUSINESS PROCESS LANDSCAPE CỦA FPT LONG CHÂU**

**CHƯƠNG 7: PHÂN TÍCH CHI TIẾT CORE PROCESS GROUP ĐƯỢC CHỌN**

**CHƯƠNG 8: TRIỂN KHAI MÔ PHỎNG BPMS BẰNG CAMUNDA PLATFORM 7**

**CHƯƠNG 9: KẾT LUẬN, HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN**

**TÀI LIỆU THAM KHẢO**

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# DANH MỤC TỪ VIẾT TẮT

| Từ viết tắt | Diễn giải |
|---|---|
| BPM | Business Process Management - Quản trị quy trình nghiệp vụ |
| BPMN | Business Process Model and Notation - Ký pháp mô hình hóa quy trình |
| BPMS | Business Process Management System - Hệ thống quản trị quy trình nghiệp vụ |
| CSKH | Chăm sóc khách hàng |
| DMN | Decision Model and Notation - Ký pháp mô hình hóa quyết định |
| O2O | Online-to-Offline |
| OMS | Order Management System - Hệ thống quản lý đơn hàng |
| OTC | Over-the-counter - Thuốc không kê đơn |
| POD/ePOD | Proof of Delivery / electronic Proof of Delivery |
| POS | Point of Sale - Hệ thống bán hàng tại điểm bán |
| Rx | Thuốc kê đơn |
| SLA | Service Level Agreement - Cam kết mức dịch vụ |
| WFMS | Workflow Management System - Hệ thống quản lý luồng công việc |

# DANH MỤC HÌNH ẢNH VÀ BẢNG BIỂU

| Mã | Nội dung |
|---|---|
| Hình 6.1 | Business process landscape của FPT Long Châu |
| Hình 7.1-7.9 | BPMN cho 9 quy trình chi tiết trong core process group |
| Hình 8.1 | BPMN tổng thể `LongChau_OTC_O2O_Order_Process` trong Camunda Modeler |
| Hình 8.2 | DMN decision table `Decision_Classify_OTC_Order` |
| Hình 8.3 | Generated task form cho task tiếp nhận yêu cầu mua thuốc |
| Hình 8.4 | Instance case `LC-001` hoàn tất thành công |
| Hình 8.5 | Instance case `LC-004` đi vào nhánh ngoại lệ tồn kho |
| Hình 8.6 | Instance case `LC-005` đi vào nhánh giao thất bại/ticket CSKH |
| Bảng 6.1 | Landscape phân loại management, core và support processes |
| Bảng 8.1 | Mapping file mô phỏng Camunda |
| Bảng 8.2 | Kịch bản demo `LC-001` đến `LC-005` |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```
"""

    conclusion = """
# Chương 9: Kết Luận, Hạn Chế Và Hướng Phát Triển

## 9.1. Kết quả đạt được

Đề tài đã xây dựng được bức tranh tổng thể về FPT Long Châu dưới góc nhìn quy trình nghiệp vụ, trong đó phân loại các nhóm quy trình thành management processes, core processes và support processes. Từ landscape này, nhóm chọn core process group **bán thuốc OTC đa kênh gắn với giao hàng O2O và xử lý dịch vụ sau bán** để phân tích sâu.

Đối với core process group được chọn, đề tài đã đặc tả 9 quy trình chi tiết từ tiếp nhận nhu cầu mua thuốc, phân loại OTC/Rx, tư vấn dược sĩ, kiểm tra tồn kho, xác nhận thanh toán, soạn hàng, bàn giao giao nhận, hoàn tất đơn hàng đến xử lý đổi trả/khiếu nại sau bán. Mỗi quy trình đều xác định mục tiêu, tác nhân, dữ liệu đầu vào, luồng xử lý, gateway, đầu ra, điểm tự động hóa và text annotation gợi ý cho BPMN.

Đề tài cũng đã xây dựng mô phỏng BPMS bằng Camunda Platform 7. BPMN được dùng để mô phỏng luồng end-to-end, DMN được dùng để phân loại đơn hàng, còn bộ dữ liệu demo giúp kiểm tra các tình huống `LC-001`, `LC-004` và `LC-005`. Qua đó, đề tài đáp ứng yêu cầu không chỉ phân tích quy trình mà còn triển khai thử trên một hệ thống quản lý quy trình.

## 9.2. Hạn chế

Hạn chế lớn nhất của đề tài là nhóm chỉ sử dụng dữ liệu công khai, không có quyền truy cập hệ thống nội bộ của FPT Long Châu. Do đó, các phần liên quan đến OMS, CRM, routing tồn kho, SLA, rule phân loại chi tiết và quy trình CSKH nội bộ được trình bày như mô hình học thuật hoặc suy luận hợp lý, không khẳng định là quy trình vận hành chính thức của doanh nghiệp.

Mô phỏng Camunda cũng chỉ dừng ở mức phục vụ môn học. Các biến như tồn kho, thanh toán, giao hàng và ticket CSKH được nhập tay hoặc mô phỏng bằng service task, chưa kết nối API thật. Ngoài ra, một số hình ảnh minh chứng cần được chụp thêm từ Camunda Modeler/Tasklist sau khi nhóm chạy instance demo trên máy.

## 9.3. Hướng phát triển

Nếu có thêm thời gian, nhóm có thể mở rộng mô hình theo ba hướng. Thứ nhất, tách 9 quy trình thành các BPMN subprocess riêng để sơ đồ dễ đọc hơn và thể hiện rõ quan hệ đầu vào - đầu ra giữa các quy trình. Thứ hai, bổ sung dashboard theo dõi SLA, thời gian chờ ở từng task, tỷ lệ ngoại lệ tồn kho, tỷ lệ giao thất bại và tỷ lệ ticket sau bán. Thứ ba, xây dựng API giả lập cho tồn kho, thanh toán, giao vận và CRM để Camunda có thể chạy demo tự động hơn thay vì nhập tay toàn bộ biến.

Ở mức thực tế, nếu doanh nghiệp triển khai, các rule về thuốc kê đơn, đổi trả, tư vấn dược và bảo mật dữ liệu khách hàng cần được xác minh bởi bộ phận pháp chế, dược sĩ chuyên môn và đội vận hành hệ thống trước khi đưa vào sử dụng.
"""

    references = """
# Tài liệu tham khảo

[1] FPT Retail Investor Relations: https://frt.vn/en/investor-relations

[2] FPT Retail Annual Report 2024: https://file.fpts.com.vn/FileStore2/File/2025/03/27/20250327_FRT_250327_Annual_Report_2024.pdf

[3] Chính sách giao hàng Long Châu, truy cập ngày 11/05/2026: https://nhathuoclongchau.com.vn/chinh-sach/chinh-sach-giao-hang

[4] Chính sách thanh toán Long Châu, truy cập ngày 11/05/2026: https://nhathuoclongchau.com.vn/chinh-sach/chinh-sach-thanh-toan

[5] Chính sách đổi trả Long Châu, truy cập ngày 11/05/2026: https://nhathuoclongchau.com.vn/chinh-sach/chinh-sach-doi-tra

[6] Hệ thống trung tâm tiêm chủng Long Châu, truy cập ngày 11/05/2026: https://tiemchunglongchau.com.vn/he-thong-trung-tam

[7] Dumas, M., La Rosa, M., Mendling, J., & Reijers, H. A. *Fundamentals of Business Process Management*. Springer.

[8] Weske, M. *Business Process Management: Concepts, Languages, Architectures*. Springer.

[9] IBM. *What is business process management?*: https://www.ibm.com/think/topics/business-process-management

[10] SAP Signavio. *Business Process Management Lifecycle*: https://www.signavio.com/wiki/bpm/business-process-management-lifecycle/

[11] APQC. *Process Frameworks*: https://www.apqc.org/process-frameworks

[12] Object Management Group. *BPMN*: https://www.omg.org/bpmn/

[13] Object Management Group. *Business Process Model and Notation, Version 2.0.2*: https://www.omg.org/spec/BPMN/2.0.2/

[14] Object Management Group. *Decision Model and Notation*: https://www.omg.org/dmn/

[15] Object Management Group. *DMN Specification*: https://www.omg.org/spec/DMN/

[16] Atlassian. *Creating a new Trello board*: https://support.atlassian.com/trello/docs/creating-a-new-board/

[17] Trello. *Butler Automation*: https://trello.com/butler-automation

[18] Camunda 7 Docs. *Business Rule Task and decision automation*: https://docs.camunda.org/get-started/quick-start/decision-automation/

[19] Camunda 7 Docs. *DMN Decision Table*: https://docs.camunda.org/manual/latest/reference/dmn/decision-table/

[20] Camunda 7 Docs. *User Task Forms*: https://docs.camunda.org/manual/latest/user-guide/task-forms/
"""

    body = "\n\n".join(chapters)
    return "\n\n".join(
        part.strip()
        for part in [front_matter, body, conclusion, references]
        if part.strip()
    ) + "\n"


def build_slides() -> str:
    return textwrap.dedent(
        """
        ---
        title: "FPT Long Châu: Quy trình bán thuốc OTC đa kênh"
        subtitle: "Giao hàng O2O, xử lý sau bán và mô phỏng BPMS bằng Camunda Platform 7"
        author: "Nhóm 11 - EC201.Q22 - Đan Nguyễn Nguyên Chương 24520007"
        date: "TP. Hồ Chí Minh, tháng 4 năm 2026"
        lang: vi-VN
        ---

        ## 1. Đề tài

        **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

        - Doanh nghiệp: FPT Long Châu thuộc hệ sinh thái FPT Retail.
        - Phạm vi: thuốc OTC, app/web/hotline, giao tận nơi hoặc nhận tại nhà thuốc, CSKH sau bán.
        - Công cụ mô phỏng chính: Camunda Platform 7 với BPMN + DMN.

        ## 2. Tổng quan doanh nghiệp

        - FPT Retail vận hành FPT Shop và FPT Long Châu.
        - FPT Long Châu là chuỗi nhà thuốc và dịch vụ sức khỏe, kết hợp nhà thuốc vật lý, kênh số và tiêm chủng.
        - Năm 2024, Long Châu đóng vai trò tăng trưởng chính trong cơ cấu FPT Retail.

        ## 3. Số liệu nền

        | Chỉ tiêu | Mốc 2024 |
        |---|---:|
        | Doanh thu Long Châu | 25.320 tỷ đồng |
        | Tăng trưởng doanh thu | 59% so với 2023 |
        | Đóng góp doanh thu hợp nhất FPT Retail | 63% |
        | Số nhà thuốc cuối 2024 | 1.943 |
        | Số trung tâm tiêm chủng cuối 2024 | 126 |

        Nguồn: FPT Retail Annual Report 2024.

        ## 4. Lý do chọn đề tài

        - Quy mô lớn và mở rộng nhanh tạo nhu cầu chuẩn hóa quy trình.
        - Bán thuốc khác bán lẻ thông thường vì có phân loại OTC/Rx, tư vấn dược sĩ và yêu cầu an toàn người dùng.
        - Mô hình O2O có nhiều điểm handoff: khách hàng, app/web, dược sĩ, nhà thuốc, thanh toán, giao vận và CSKH.
        - Đề tài đủ dữ liệu công khai để phân tích và đủ tình huống để mô hình hóa BPMN/DMN.

        ## 5. Mục tiêu đề tài

        - Xây dựng business process landscape cho FPT Long Châu.
        - Chọn core process group để phân tích sâu.
        - Đặc tả 5-10 quy trình có lane, data object, gateway và annotation.
        - Mô phỏng BPMS bằng Camunda Platform 7.
        - Đề xuất tự động hóa một số nghiệp vụ: phân loại đơn, routing tồn kho, tracking giao hàng, ticket CSKH.

        ## 6. Phương pháp nghiên cứu

        - Phân tích tài liệu thứ cấp: báo cáo thường niên, chính sách giao hàng, thanh toán, đổi trả.
        - Benchmark quy trình tương tự trong bán lẻ đa kênh, giao hàng và chăm sóc sau bán.
        - Mô hình hóa bằng BPMN để thể hiện luồng công việc và trách nhiệm.
        - Mô hình hóa bằng DMN để tách rule phân loại đơn ra khỏi BPMN.
        - Mô phỏng bằng Camunda để kiểm tra luồng chuẩn và luồng ngoại lệ.

        ## 7. Cơ sở lý thuyết

        | Khái niệm | Vai trò trong đồ án |
        |---|---|
        | BPM | Nhìn doanh nghiệp theo chuỗi quy trình thay vì phòng ban rời rạc |
        | Landscape | Xác định management, core và support processes |
        | BPMN | Mô tả ai làm gì, theo thứ tự nào, rẽ nhánh ở đâu |
        | DMN | Chuẩn hóa quyết định nghiệp vụ lặp lại |
        | BPMS | Mô phỏng quy trình có task, biến, gateway và instance |

        ## 8. Business process landscape

        | Nhóm | Ví dụ process group |
        |---|---|
        | Management | Quản trị chiến lược đa kênh, danh mục sản phẩm, tuân thủ dược, chất lượng dịch vụ |
        | Core | Tiếp nhận nhu cầu, phân loại OTC/Rx, tư vấn, tồn kho, thanh toán, giao hàng, sau bán |
        | Support | Tồn kho, nhà cung cấp, đào tạo dược sĩ, app/web/POS/CRM/OMS, kế toán, pháp chế |

        ## 9. Core process group được chọn

        **Bán thuốc OTC đa kênh gắn với giao hàng O2O và xử lý dịch vụ sau bán**

        - Điểm bắt đầu: khách phát sinh nhu cầu qua app, web hoặc hotline.
        - Điểm kết thúc: đơn hoàn tất hoặc ticket sau bán được xử lý.
        - Tác nhân chính: khách hàng, kênh số, OMS/POS, dược sĩ, nhà thuốc/kho, thanh toán, giao vận, CSKH.
        - Phù hợp BPMN/DMN vì có nhiều gateway và ngoại lệ.

        ## 10. 9 quy trình chi tiết

        1. Tiếp nhận nhu cầu mua thuốc OTC đa kênh.
        2. Kiểm tra toa và phân loại OTC/Rx.
        3. Tư vấn dược sĩ và xác nhận sản phẩm.
        4. Kiểm tra tồn kho và chọn điểm xử lý.
        5. Xác nhận thanh toán và tạo đơn hàng.
        6. Soạn hàng, kiểm thuốc và đóng gói.
        7. Bàn giao giao hàng hoặc chuẩn bị nhận tại nhà thuốc.
        8. Hoàn tất giao/click-and-collect.
        9. Xử lý đổi trả, khiếu nại và tư vấn sau bán.

        ## 11. Điểm tự động hóa đề xuất

        - Validate thông tin khách hàng, địa chỉ, số điện thoại và trường bắt buộc.
        - OCR ảnh toa để hỗ trợ đọc thông tin ban đầu.
        - Rule engine/DMN phân loại đơn OTC/Rx, cần dược sĩ hoặc ngoại lệ.
        - Routing engine chọn nhà thuốc/kho dựa trên tồn kho, khoảng cách và SLA.
        - Gateway tự động rẽ nhánh theo thanh toán, tồn kho, hình thức nhận và kết quả giao.
        - Tự động tạo ticket CSKH khi giao thất bại hoặc có phản hồi tiêu cực.

        ## 12. Vì sao chọn Camunda Platform 7

        - Phù hợp yêu cầu BPMS hơn một board trạng thái.
        - Hỗ trợ BPMN để mô tả luồng end-to-end.
        - Hỗ trợ DMN để mô phỏng rule phân loại đơn.
        - Có user task, service task, gateway và process variables.
        - Có thể chạy nhiều case demo trên cùng một process.

        Trello/Base.vn chỉ dùng minh họa phụ nếu cần.

        ## 13. Artifact Camunda

        | File | Vai trò |
        |---|---|
        | `long-chau-otc-o2o-process.bpmn` | BPMN process tổng thể |
        | `phan-loai-don-hang.dmn` | Decision table phân loại đơn |
        | `demo-data.json` | Dữ liệu walkthrough để nhập tay |
        | `README.md` | Hướng dẫn mở, deploy và chụp minh chứng |

        ## 14. DMN phân loại đơn hàng

        Input chính:

        - `hasPrescription`
        - `isPrescriptionDrug`
        - `needsConsultation`
        - `stockStatus`
        - `fulfillmentType`

        Output chính:

        - `nextTask`
        - `priority`
        - `exceptionFlag`
        - `note`

        ## 15. Case demo bắt buộc

        | Case | Tình huống | Kết quả kỳ vọng |
        |---|---|---|
        | `LC-001` | OTC thuần, COD, giao thành công | Kết thúc ở `Don hoan tat` |
        | `LC-004` | OTC nhưng thiếu tồn kho | Mở ticket điều phối/tồn kho |
        | `LC-005` | Giao tận nơi nhưng khách từ chối nhận | Mở ticket CSKH |

        ## 16. Kết luận

        - Landscape giúp xác định đúng vị trí của quy trình OTC O2O trong toàn doanh nghiệp.
        - 9 quy trình chi tiết đáp ứng yêu cầu 5-10 BPMN có lane, data object, gateway và annotation.
        - Camunda Platform 7 giúp chứng minh khả năng mô phỏng BPMS bằng BPMN + DMN.
        - Hạn chế chính: mô hình dựa trên dữ liệu công khai, chưa phải quy trình nội bộ chính thức của FPT Long Châu.
        """
    ).strip() + "\n"


def run_pandoc(source: Path, output: Path, extra_args: list[str]) -> None:
    command = ["pandoc", str(source), "-o", str(output), *extra_args]
    subprocess.run(command, check=True, cwd=PROJECT_DIR)


def copy_reference_media() -> None:
    media_dir = BUILD_DIR / "media"
    media_dir.mkdir(exist_ok=True)
    with zipfile.ZipFile(REFERENCE_DOCX) as docx:
        for item in docx.namelist():
            if not item.startswith("word/media/"):
                continue
            target = media_dir / Path(item).name
            target.write_bytes(docx.read(item))


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    BUILD_DIR.mkdir(exist_ok=True)
    copy_reference_media()

    report_md = BUILD_DIR / "EC201-FPT-Long-Chau-report-source.md"
    slides_md = BUILD_DIR / "EC201-FPT-Long-Chau-slides.md"
    report_docx = BUILD_DIR / "EC201-FPT-Long-Chau-report-source.docx"
    slides_pptx = OUT_DIR / "EC201-FPT-Long-Chau-slides.pptx"

    report_md.write_text(build_report(), encoding="utf-8")
    slides_md.write_text(build_slides(), encoding="utf-8")

    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise RuntimeError("pandoc is required to build DOCX/PPTX")

    run_pandoc(
        report_md,
        report_docx,
        ["--from=markdown+raw_attribute", f"--reference-doc={REFERENCE_DOCX}"],
    )
    run_pandoc(slides_md, slides_pptx, ["--slide-level=2"])
    patch_pptx_layout(slides_pptx, REFERENCE_PPTX)

    print(f"Built {report_md.relative_to(PROJECT_DIR)}")
    print(f"Built {report_docx.relative_to(PROJECT_DIR)}")
    print(f"Built {slides_md.relative_to(PROJECT_DIR)}")
    print(f"Built {slides_pptx.relative_to(PROJECT_DIR)}")


if __name__ == "__main__":
    main()
