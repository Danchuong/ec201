#!/usr/bin/env python3

from __future__ import annotations

import html
import textwrap
from pathlib import Path


WIDTH = 1600
HEIGHT = 900
ROOT = Path(__file__).resolve().parent
GENERATED_DIR = ROOT / "generated"

BODY_FONT = "Inter, Arial, Helvetica, sans-serif"
MONO_FONT = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

BG_TOP = "#071420"
BG_BOTTOM = "#0b1f2e"
PANEL = "#10273a"
PANEL_ALT = "#0f3043"
TEXT = "#e2ebf3"
MUTED = "#9fb3c8"
TEAL = "#47d7ac"
AMBER = "#f2b24f"
RED = "#ef6f6c"
BLUE = "#5aa9ff"


def esc(value: str) -> str:
    return html.escape(str(value), quote=False)


def wrap_lines(text: str, width: float, font_size: int, mono: bool = False) -> list[str]:
    max_chars = max(14, int(width / (font_size * (0.61 if mono else 0.57))))
    lines: list[str] = []

    for paragraph in str(text).split("\n"):
        if not paragraph.strip():
            lines.append("")
            continue
        lines.extend(
            textwrap.wrap(
                paragraph,
                max_chars,
                break_long_words=False,
                break_on_hyphens=False,
            )
        )

    return lines or [""]


class Slide:
    def __init__(self, title: str, subtitle: str = "") -> None:
        self.title = title
        self.subtitle = subtitle
        self.elements: list[str] = []
        self.elements.append(
            f'<rect x="0" y="0" width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)" />'
        )
        self.elements.append(
            '<circle cx="1380" cy="120" r="160" fill="#13334a" opacity="0.38" />'
        )
        self.elements.append(
            '<circle cx="150" cy="760" r="130" fill="#1a4155" opacity="0.28" />'
        )
        self.elements.append(
            '<rect x="72" y="56" width="120" height="10" rx="5" fill="#47d7ac" />'
        )
        self.text(72, 118, title, 42, 700, TEXT)
        if subtitle:
            self.text_block(72, 154, 1450, subtitle, 21, MUTED)

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str = PANEL,
        stroke: str = "#21425b",
        rx: int = 28,
    ) -> None:
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2" />'
        )

    def text(
        self,
        x: float,
        y: float,
        value: str,
        size: int,
        weight: int | str = 400,
        color: str = TEXT,
        family: str = BODY_FONT,
    ) -> None:
        self.elements.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="{family}">{esc(value)}</text>'
        )

    def text_block(
        self,
        x: float,
        y: float,
        width: float,
        text: str,
        size: int,
        color: str = TEXT,
        weight: int | str = 400,
        family: str = BODY_FONT,
        line_height: float = 1.38,
        mono: bool = False,
    ) -> float:
        lines = wrap_lines(text, width, size, mono=mono)
        return self.lines(
            x,
            y,
            lines,
            size,
            color=color,
            weight=weight,
            family=family,
            line_height=line_height,
        )

    def lines(
        self,
        x: float,
        y: float,
        lines: list[str],
        size: int,
        color: str = TEXT,
        weight: int | str = 400,
        family: str = BODY_FONT,
        line_height: float = 1.38,
    ) -> float:
        cursor = y
        step = size * line_height
        for line in lines:
            self.text(x, cursor, line or " ", size, weight, color, family)
            cursor += step
        return cursor

    def bullets(
        self,
        x: float,
        y: float,
        width: float,
        items: list[str],
        size: int = 24,
        color: str = TEXT,
    ) -> float:
        cursor = y
        for item in items:
            lines = wrap_lines(item, width - 30, size)
            for index, line in enumerate(lines):
                prefix = "• " if index == 0 else "  "
                self.text(x, cursor, f"{prefix}{line}", size, 400, color)
                cursor += size * 1.42
            cursor += 4
        return cursor

    def pill(self, x: float, y: float, label: str, fill: str, text_fill: str = "#05131d") -> None:
        width = max(120, 28 + len(label) * 11)
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="40" rx="20" fill="{fill}" />'
        )
        self.text(x + 16, y + 27, label, 20, 700, text_fill)

    def save(self, path: Path) -> None:
        defs = f"""
<defs>
  <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{BG_TOP}" />
    <stop offset="100%" stop-color="{BG_BOTTOM}" />
  </linearGradient>
</defs>
"""
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">'
            + defs
            + "".join(self.elements)
            + "</svg>\n"
        )
        path.write_text(svg, encoding="utf-8")


def render_environment_slide() -> Slide:
    slide = Slide(
        "Môi trường demo version 9 và AI Agent đang hoạt động",
        "Camunda BPM 7 chạy trên home server public, worker gọi endpoint OpenAI-compatible tại http://171.244.185.173:8317 với model GPT-5.4.",
    )
    slide.rect(72, 232, 480, 560)
    slide.rect(576, 232, 438, 560, fill=PANEL_ALT)
    slide.rect(1038, 232, 490, 560)

    slide.text(104, 280, "Triển khai thật trên home server", 26, 700, TEAL)
    slide.bullets(
        104,
        322,
        400,
        [
            "Camunda Web Apps: http://171.244.185.173:18080/camunda/",
            "Engine REST: http://171.244.185.173:18080/engine-rest",
            "AI endpoint: http://171.244.185.173:8317 / model gpt-5.4",
            "SSH quản trị: ssh ojcloud@100.103.107.56",
            "Quy trình triển khai: LongChau_OTC_Lab1_Process version 9",
        ],
        size=22,
    )

    slide.text(608, 280, "Container đang chạy", 26, 700, AMBER)
    slide.rect(608, 314, 374, 204, fill="#0a1b2a", stroke="#23435d", rx=20)
    slide.lines(
        636,
        358,
        [
            "camunda-lab1          healthy   :18080",
            "camunda-lab1-workers  running",
            "camunda-lab1-mailpit  healthy   :18025",
        ],
        24,
        family=MONO_FONT,
        color="#d6e8f7",
        line_height=1.6,
    )
    slide.text_block(
        608,
        572,
        350,
        "Case dùng để lấy proof mới: businessKey AGENT-LIVE-011, orderId LC-AGENT-LIVE-011, đã có đủ log AI, email và trạng thái completed trên server.",
        22,
        MUTED,
    )

    slide.text(1070, 280, "Điểm nhấn AI Agent", 26, 700, BLUE)
    slide.bullets(
        1070,
        322,
        400,
        [
            "AI Agent sàng lọc đơn OTC và tự quyết định có cần đi qua bước Tư vấn và xác nhận đơn OTC hay không.",
            "AI Agent viết lại subject và body email giao dịch dựa trên ngữ cảnh đơn hàng thật.",
            "Fallback logic vẫn giữ quy trình chạy ổn nếu AI API lỗi hoặc trả về dữ liệu không chuẩn.",
        ],
        size=22,
    )
    slide.pill(1070, 688, "AI source: openai_api", TEAL)
    slide.pill(1290, 688, "Model: gpt-5.4", AMBER)
    return slide


def render_logs_slide() -> Slide:
    slide = Slide(
        "Log chạy thật của AI Agent và BOT trên case AGENT-LIVE-011",
        "Case version 9 này buộc AI phải đẩy sang bước dược sĩ dù needConsultation = false, sau đó chuỗi BOT giao nhận và email vẫn hoàn tất bình thường.",
    )
    slide.rect(72, 232, 980, 582, fill="#091826", stroke="#21425b")
    slide.rect(1084, 232, 444, 582, fill=PANEL_ALT)
    slide.text(104, 280, "Log worker lấy trực tiếp từ server", 26, 700, TEAL)
    slide.lines(
        104,
        332,
        [
            "[AI AGENT ai-order-triage] orderId=LC-AGENT-LIVE-011 risk=medium",
            "suggestedConsultation=true decision=pharmacist_review_required source=openai_api",
            "[BOT check-stock] orderId=LC-AGENT-LIVE-011 stockStatus=in_stock",
            "decision=reserve_now",
            "[BOT reserve-stock] orderId=LC-AGENT-LIVE-011",
            "allocationStatus=reserved_local",
            "warehouse=STORE-HCM-01",
            "[BOT plan-fulfillment] orderId=LC-AGENT-LIVE-011",
            "serviceLevel=standard_4h",
            "provider=Long Châu Delivery",
            "[BOT create-delivery] orderId=LC-AGENT-LIVE-011",
            "fulfillmentType=delivery",
            "deliveryStatus=created",
            "[BOT send-notification] orderId=LC-AGENT-LIVE-011",
            "scenario=delivery_created",
            "channel=email recipient=nguyenchuongdannguyen760@gmail.com aiEmail=openai_api",
        ],
        20,
        family=MONO_FONT,
        color="#d5e8f5",
        line_height=1.48,
    )

    slide.text(1116, 280, "Điểm kiểm chứng", 26, 700, AMBER)
    slide.text_block(
        1116,
        324,
        360,
        "AI Agent: risk = medium,\nsuggestedConsultation = true,\ndecision = pharmacist_review_required.",
        18,
    )
    slide.text_block(
        1116,
        454,
        360,
        "Sau bước dược sĩ,\nBOT hoàn tất chuỗi tồn kho,\ngiao nhận và soạn email xác nhận đơn OTC.",
        18,
    )
    slide.pill(1116, 680, "case: AGENT-LIVE-011", BLUE, "#071420")
    slide.pill(1116, 732, "state: COMPLETED", TEAL)
    return slide


def render_completed_slide() -> Slide:
    slide = Slide(
        "Case AGENT-LIVE-011 đã hoàn tất trên version 9",
        "Đây là case proof chính để đồng bộ video, report và BPMN sau khi chuẩn hóa lại tên quy trình theo BPMN hiện tại.",
    )
    slide.rect(72, 232, 454, 572)
    slide.rect(550, 232, 454, 572, fill=PANEL_ALT)
    slide.rect(1028, 232, 500, 572)

    slide.text(104, 280, "Thông tin history", 26, 700, TEAL)
    slide.lines(
        104,
        330,
        [
            "businessKey: AGENT-LIVE-011",
            "orderId: LC-AGENT-LIVE-011",
            "state: COMPLETED",
            "processVersion: 9",
            "start: 2026-05-14 15:28:38 ICT",
            "end:   2026-05-14 15:30:21 ICT",
        ],
        24,
        family=MONO_FONT,
        color="#d6e8f7",
        line_height=1.55,
    )
    slide.text_block(104, 585, 380, "processKey: LongChau_OTC_Lab1_Process", 20, MUTED, family=MONO_FONT, mono=True)
    slide.text_block(104, 635, 380, "deploymentId: 3b82355f-4f46-11f1-93c4-9a32512cf391", 20, MUTED, family=MONO_FONT, mono=True)

    slide.text(582, 280, "Chuỗi bước đã đi qua", 26, 700, AMBER)
    slide.bullets(
        582,
        324,
        360,
        [
            "Tiếp nhận đơn OTC",
            "Sàng lọc đơn OTC -> pharmacist_review_required",
            "Tư vấn và xác nhận đơn OTC",
            "Kiểm tra tồn kho -> Giữ hàng và khóa tồn kho -> Lập kế hoạch giao nhận -> Tạo lệnh giao nhận",
            "Soạn email xác nhận đơn OTC -> Xác nhận kết quả giao nhận -> Đơn OTC đã hoàn tất",
        ],
        size=22,
    )

    slide.text(1060, 280, "Điểm chứng minh bài làm", 26, 700, BLUE)
    slide.bullets(
        1060,
        324,
        400,
        [
            "AI Agent đã thực sự điều phối nhánh dược sĩ dù input ban đầu để needConsultation = false.",
            "notificationStatus = email_sent, aiEmailSource = openai_api, aiEmailEnhanced = true.",
            "Toàn bộ flow kết thúc ở end event Đơn OTC đã hoàn tất trên đúng process version 9 đang deploy ở server.",
        ],
        size=22,
    )
    slide.pill(1060, 696, "aiDecision: pharmacist_review_required", TEAL)
    slide.pill(1060, 748, "email: openai_api / enhanced=true", AMBER)
    return slide


def render_decision_slide() -> Slide:
    slide = Slide(
        "AI Agent tự điều phối bước Tư vấn và xác nhận đơn OTC",
        "Case thật AGENT-LIVE-011 được nhập với needConsultation = false, nhưng AI vẫn tự đẩy sang nhánh dược sĩ vì phát hiện triệu chứng cần review.",
    )
    slide.rect(72, 232, 448, 572)
    slide.rect(544, 232, 432, 572, fill=PANEL_ALT)
    slide.rect(1000, 232, 528, 572)

    slide.text(104, 280, "Đầu vào case thật", 26, 700, TEAL)
    slide.bullets(
        104,
        324,
        360,
        [
            "businessKey: AGENT-LIVE-011",
            "needConsultation: false",
            "requestedStockStatus: IN_STOCK",
            "Triệu chứng: Ho nhiều, đau họng, sốt nhẹ 38 độ từ tối qua",
            "Ghi chú: Khách cần thuốc OTC phù hợp, chưa dùng thuốc trước đó",
        ],
        size=22,
    )

    slide.text(576, 280, "Kết quả AI Agent", 26, 700, AMBER)
    slide.pill(576, 324, "risk: medium", AMBER)
    slide.pill(730, 324, "source: openai_api", TEAL)
    slide.pill(576, 378, "suggestedConsultation: true", BLUE, "#071420")
    slide.pill(576, 432, "decision: pharmacist_review_required", TEAL)
    slide.pill(576, 486, "confidence: high", AMBER)
    slide.pill(576, 540, "model: gpt-5.4", BLUE, "#071420")
    slide.text_block(
        576,
        610,
        336,
        "AI summary: Khách báo ho nhiều, đau họng, sốt nhẹ 38°C từ tối qua; AI đánh giá cần dược sĩ rà soát để tư vấn OTC phù hợp và sàng lọc dấu hiệu nặng.",
        21,
        MUTED,
    )

    slide.text(1032, 280, "Hành động AI ghi vào engine", 26, 700, BLUE)
    slide.text_block(
        1032,
        326,
        436,
        "aiAgentNextAction: Chuyển sang dược sĩ để xác minh tuổi, bệnh nền, dị ứng, thuốc đang dùng và tư vấn OTC phù hợp trước khi tiếp tục giao nhận.",
        20,
    )
    slide.text_block(
        1032,
        520,
        436,
        "aiCustomerAdvice: Nghỉ ngơi, uống nước ấm, súc họng nước muối và đi khám sớm nếu sốt cao, khó thở, đau ngực hoặc không cải thiện sau 2-3 ngày.",
        20,
        MUTED,
    )
    return slide


def render_email_slide() -> Slide:
    slide = Slide(
        "AI Agent soạn lại email giao dịch bằng GPT-5.4",
        "Worker send-notification của case AGENT-LIVE-011 ghi aiEmailSource = openai_api và notificationStatus = email_sent ngay trên server thật.",
    )
    slide.rect(72, 232, 420, 572)
    slide.rect(516, 232, 1012, 572, fill=PANEL_ALT)

    slide.text(104, 280, "Metadata email", 26, 700, TEAL)
    slide.bullets(
        104,
        324,
        332,
        [
            "aiEmailSource: openai_api",
            "aiEmailModelUsed: gpt-5.4",
            "aiEmailEnhanced: true",
            "notificationStatus: email_sent",
            "recipient: nguyenchuongdannguyen760@gmail.com",
            "shipmentId: SHIP-IVE011",
            "serviceLevel: standard_4h",
        ],
        size=20,
    )

    slide.text(548, 280, "Nội dung email sau khi AI viết lại", 26, 700, AMBER)
    slide.rect(548, 316, 948, 438, fill="#0b1a28", stroke="#2a4b65", rx=24)
    slide.text_block(
        584,
        360,
        870,
        "Subject: [Long Châu] Đơn OTC LC-AGENT-LIVE-011 đang được giao",
        24,
        TEXT,
        700,
    )
    slide.text_block(
        584,
        420,
        870,
        "Preview: Đơn OTC LC-AGENT-LIVE-011 đã được tạo giao hàng. Mã giao hàng: SHIP-IVE011.",
        22,
        MUTED,
    )
    slide.text_block(
        584,
        486,
        870,
        "Xin chào Đan Nguyễn Nguyên Chương,\n\nĐơn OTC mã LC-AGENT-LIVE-011 của Quý khách đã được tạo giao hàng. Mã giao hàng: SHIP-IVE011. Thời gian dự kiến: standard_4h.\n\nHiện đơn đang được chuyển dược sĩ rà soát để tư vấn OTC phù hợp dựa trên thông tin Quý khách đã cung cấp.\n\nTrong lúc chờ tư vấn, Quý khách nên nghỉ ngơi, uống nhiều nước ấm và giữ ấm cổ.",
        18,
        TEXT,
    )
    return slide


def render_server_slide() -> Slide:
    slide = Slide(
        "Lab 1 đã triển khai lên home server public",
        "Hệ thống không chỉ chạy local bằng Docker mà đã được đưa lên IP public để truy cập, quay video và demo trực tiếp trước lớp.",
    )
    slide.rect(72, 232, 492, 572)
    slide.rect(588, 232, 456, 572, fill=PANEL_ALT)
    slide.rect(1068, 232, 460, 572)

    slide.text(104, 280, "Thông tin truy cập", 26, 700, TEAL)
    slide.bullets(
        104,
        324,
        404,
        [
            "Camunda Web Apps: http://171.244.185.173:18080/camunda/",
            "Engine REST: http://171.244.185.173:18080/engine-rest",
            "Mailpit UI: http://171.244.185.173:18025/",
            "SSH quản trị: ssh ojcloud@100.103.107.56",
        ],
        size=22,
    )
    slide.text_block(
        104,
        592,
        404,
        "Quy trình hiện hành trên server: LongChau_OTC_Lab1_Process version 9.",
        22,
        MUTED,
    )

    slide.text(620, 280, "Container và runtime", 26, 700, AMBER)
    slide.rect(620, 322, 392, 188, fill="#0a1b2a", stroke="#23435d", rx=20)
    slide.lines(
        648,
        364,
        [
            "camunda-lab1          healthy",
            "camunda-lab1-workers  running",
            "camunda-lab1-mailpit  healthy",
        ],
        24,
        family=MONO_FONT,
        color="#d6e8f7",
        line_height=1.6,
    )
    slide.text_block(
        620,
        568,
        360,
        "Latest proof case: AGENT-LIVE-011 / LC-AGENT-LIVE-011 / state COMPLETED.",
        22,
        MUTED,
    )

    slide.text(1100, 280, "Giá trị đối với Lab 1", 26, 700, BLUE)
    slide.bullets(
        1100,
        324,
        380,
        [
            "Đáp ứng trực tiếp yêu cầu triển khai lên Cloud / VPS / Home Server của đề bài.",
            "Có thể truy cập public để quay video, thao tác Camunda và cho giảng viên xem live.",
            "Worker, Mailpit và engine tách riêng container nên dễ quan sát log, email và trạng thái runtime.",
        ],
        size=22,
    )
    slide.pill(1100, 696, "version 9 đang chạy trên server", TEAL)
    return slide


def main() -> None:
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)

    outputs = {
        "05-environment-slide.svg": render_environment_slide(),
        "06-worker-logs-slide.svg": render_logs_slide(),
        "07-completed-proof-slide.svg": render_completed_slide(),
        "09-ai-agent-decision-slide.svg": render_decision_slide(),
        "10-ai-email-slide.svg": render_email_slide(),
        "proof-home-server.svg": render_server_slide(),
    }

    for filename, slide in outputs.items():
        slide.save(GENERATED_DIR / filename)

    print(GENERATED_DIR)


if __name__ == "__main__":
    main()
