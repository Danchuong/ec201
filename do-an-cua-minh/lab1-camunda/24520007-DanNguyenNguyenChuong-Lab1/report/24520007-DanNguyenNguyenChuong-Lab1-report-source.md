---
title: "BÁO CÁO LAB 1 CÁ NHÂN"
author: "Đan Nguyễn Nguyên Chương - 24520007"
date: "14/05/2026"
lang: "vi-VN"
---

# Thông tin chung

| Nội dung | Thông tin |
|---|---|
| Họ và tên | Đan Nguyễn Nguyên Chương |
| MSSV | 24520007 |
| Lớp | EC201.Q22 |
| Nhóm đồ án | Nhóm 11 |
| Giảng viên hướng dẫn | Trình Trọng Tín |
| Tên bài lab | Lab 1 (Cá nhân) - Cài đặt Camunda BPM, chạy sample code, triển khai 1 quy trình |

## Mục tiêu thực hiện

Trong Lab 1 này, em thực hiện bốn phần việc chính:

1. Cài đặt và chạy được Camunda BPM 7 bằng Docker.
2. Chạy hai ví dụ chính thức của Camunda là `Order Process` và `Granting Loans`.
3. Thiết kế và triển khai một quy trình BPMN cá nhân rút gọn từ đồ án nhóm về xử lý đơn thuốc OTC đa kênh tại FPT Long Châu.
4. Triển khai quy trình lên home server public, tích hợp AI Agent và các BOT external task để demo nghiệp vụ tự động hóa.

# 1. Cài đặt Camunda BPM

Em cài đặt Camunda BPM 7 bằng Docker Compose để thuận tiện cho việc chạy local và triển khai lại trên server.

## 1.1. Môi trường sử dụng

- Camunda Platform 7
- Docker / Docker Compose
- Node.js cho external task worker
- Camunda Modeler Desktop để vẽ BPMN và Camunda Form

## 1.2. Lệnh chạy local

```bash
cd docker
docker compose up -d
docker compose up -d --build workers
```

Sau khi chạy xong, em truy cập các địa chỉ sau:

- Camunda Web Apps: `http://localhost:18080/camunda/`
- Engine REST: `http://localhost:18080/engine-rest`
- Mailpit UI: `http://localhost:18025/`

![Môi trường Camunda và thông tin triển khai](video-assets/fresh/05-environment-slide.png){ width=92% }

# 2. Chạy các ví dụ chính thức của Camunda

Để đáp ứng đúng yêu cầu Lab 1, em chạy hai ví dụ chính thức từ mã nguồn ví dụ của Camunda. Cả hai ví dụ đều được deploy và chạy trên engine thật tại home server.

## 2.1. Ví dụ Order Process

Ví dụ `Order Process` được lấy từ repo chính thức `camunda/camunda-external-task-client-js`, đường dẫn `examples/order/assets/order.bpmn`.

Kết quả chạy thực tế:

- Process key: `Order_Process`
- Tên hiển thị: `Order Process`
- Version chạy: `1`
- Process instance đã hoàn tất: `5ec1fb2d-4f43-11f1-93c4-9a32512cf391`

![Bằng chứng chạy ví dụ Order Process](proof-media/proof-order-sample.png){ width=92% }

## 2.2. Ví dụ Granting Loans

Ví dụ `Granting Loans` được lấy từ repo chính thức `camunda/camunda-external-task-client-js`, đường dẫn `examples/granting-loans/assets/loan-process.bpmn`.

Kết quả chạy thực tế:

- Process key: `loan_process`
- Tên hiển thị: `Granting Loans`
- Version chạy: `1`
- Process instance đã hoàn tất: `5edd4b69-4f43-11f1-93c4-9a32512cf391`

![Bằng chứng chạy ví dụ Granting Loans](proof-media/proof-loan-sample.png){ width=92% }

# 3. Quy trình cá nhân triển khai trong Lab 1

## 3.1. Tên quy trình

**Xử lý đơn thuốc OTC đa kênh**

Quy trình này được rút gọn từ đồ án nhóm 11 về bài toán bán thuốc OTC, điều phối giao nhận và xử lý sau bán tại FPT Long Châu. Phiên bản Lab 1 tập trung vào các bước bắt buộc cần có trong môn thực hành và bổ sung thêm AI Agent để tăng tính tự động hóa.

## 3.2. Mô hình BPMN đã triển khai

Quy trình gồm các bước chính:

1. Yêu cầu mua OTC được tạo.
2. Nhân viên tiếp nhận đơn OTC.
3. AI Agent sàng lọc đơn OTC và tự quyết định có cần đẩy sang dược sĩ hay không.
4. Bước `Tư vấn và xác nhận đơn OTC` được mở nếu AI Agent phát hiện tình huống cần review.
5. BOT kiểm tra tồn kho, điều phối hub khi cần và chờ timer 2 phút.
6. BOT giữ hàng, lập kế hoạch giao nhận, tạo lệnh giao nhận.
7. AI Agent soạn email xác nhận đơn OTC hoặc email chăm sóc sau bán.
8. Người dùng hoàn tất bước `Xác nhận kết quả giao nhận`.
9. BOT tạo yêu cầu chăm sóc sau bán khi giao thất bại hoặc khách từ chối nhận.

![Runtime BPMN của quy trình cá nhân](video-assets/fresh/08-cockpit-ai-agent-runtime.png){ width=92% }

## 3.3. Đối chiếu với yêu cầu bắt buộc của đề bài

| Yêu cầu | Thành phần trong quy trình |
|---|---|
| Camunda Form | `order-intake.form`, `pharmacist-review.form`, `delivery-confirmation.form` |
| XOR gateway | `Có cần tư vấn bởi dược sĩ không?`, `Đơn OTC được chấp thuận?`, `Có cần điều phối tồn kho từ hub không?`, `Giao nhận thành công?` |
| Timer event | `Đã chờ điều phối tồn kho đủ 2 phút` |
| User Task | `Tiếp nhận đơn OTC`, `Tư vấn và xác nhận đơn OTC`, `Xác nhận kết quả giao nhận` |
| Manual Task | `Soạn hàng và đóng gói đơn OTC` |
| Service Task | `Sàng lọc đơn OTC`, `Kiểm tra tồn kho`, `Giữ hàng và khóa tồn kho`, `Lập kế hoạch giao nhận`, `Tạo lệnh giao nhận`, `Soạn email xác nhận đơn OTC`, `Tạo yêu cầu chăm sóc sau bán`, `Soạn email chăm sóc sau bán` |
| BOT lập trình | Các worker Node.js trong `src/workers/` |

# 4. Biểu mẫu Camunda Form

Quy trình cá nhân có ba biểu mẫu chính, tất cả đều được tạo bằng Camunda Form.

## 4.1. Form tiếp nhận đơn OTC

Form đầu vào cho phép nhập mã đơn, thông tin khách hàng, hình thức nhận hàng, ưu tiên đơn, tình huống tồn kho mô phỏng, triệu chứng và ghi chú OTC.

![Form tiếp nhận đơn OTC](media/step-07-order-form.png){ width=88% }

## 4.2. Form dược sĩ review

Form này dùng khi AI Agent phát hiện nguy cơ cần tư vấn thêm hoặc khi người dùng chủ động chọn cần dược sĩ tư vấn.

![Form dược sĩ tư vấn](media/step-10-pharmacist-form.png){ width=88% }

## 4.3. Form xác nhận giao/nhận hàng

Form cuối cùng ghi nhận kết quả giao hàng thành công, thất bại hoặc khách từ chối nhận.

![Form xác nhận giao hàng](media/step-12-delivery-form.png){ width=88% }

# 5. AI Agent và các BOT tự động

Phần tự động hóa trong bài làm không dừng ở mức “complete service task”, mà được chia thành AI Agent và nhiều worker nghiệp vụ khác nhau.

## 5.1. AI Agent sàng lọc đơn OTC

AI Agent đọc hai trường `orderSymptoms` và `orderNote`, sau đó sinh ra các biến nghiệp vụ như:

- `aiRiskLevel`
- `aiSuggestedConsultation`
- `aiSummary`
- `aiRedFlags`
- `aiAgentDecision`
- `aiAgentNextAction`
- `aiPharmacistBrief`
- `aiCustomerAdvice`
- `aiConfidence`

Điểm quan trọng là AI Agent có thể **ép luồng sang bước `Tư vấn và xác nhận đơn OTC`**, kể cả khi người dùng không tự chọn checkbox tư vấn, nếu phát hiện triệu chứng có red flag.

![Bằng chứng AI Agent tự điều phối nhánh tư vấn](video-assets/fresh/09-ai-agent-decision-slide.png){ width=92% }

## 5.2. Các external task worker

| Topic | File worker | Vai trò |
|---|---|---|
| `check-stock` | `check-stock-worker.js` | Phân tích tồn kho và quyết định hướng điều phối |
| `reserve-stock` | `reserve-stock-worker.js` | Giữ hàng và khóa tồn |
| `plan-fulfillment` | `plan-fulfillment-worker.js` | Lập kế hoạch giao nhận và SLA |
| `create-delivery` | `create-delivery-worker.js` | Tạo lệnh giao/nhận hàng |
| `send-notification` | `send-notification-worker.js` | Soạn và gửi email xác nhận / CSKH |
| `after-sales` | `after-sales-worker.js` | Mở ticket chăm sóc khách hàng sau bán |

![Log worker và AI Agent khi chạy thật](video-assets/fresh/06-worker-logs-slide.png){ width=92% }

## 5.3. AI Agent soạn email

Ngoài bước triage, em còn tích hợp AI vào bước gửi email. Worker `send-notification` gọi model AI để viết lại tiêu đề và nội dung email theo ngữ cảnh đơn hàng, sau đó mới gửi qua SMTP.

Điều này giúp bài làm có thêm một chức năng AI rõ ràng, có thể nhìn thấy trực tiếp trong log và trong nội dung email nhận được.

![AI Agent soạn lại email giao dịch](video-assets/fresh/10-ai-email-slide.png){ width=92% }

# 6. Kịch bản chạy quy trình cá nhân

Khi demo quy trình, em chạy theo đúng thứ tự nghiệp vụ sau:

1. Đăng nhập Camunda Tasklist.
2. Start process instance mới.
3. Hoàn tất form tiếp nhận đơn OTC.
4. Quan sát AI Agent quyết định có cần dược sĩ review hay không.
5. Nếu có review, hoàn tất bước dược sĩ tư vấn.
6. Quan sát BOT xử lý tồn kho, điều phối, giữ hàng, lập kế hoạch giao nhận.
7. Hoàn tất bước `Xác nhận kết quả giao nhận`.
8. Quan sát quy trình kết thúc hoặc mở nhánh CSKH nếu giao thất bại.

Một số ảnh chụp khi chạy quy trình:

![Đăng nhập Camunda Tasklist](media/step-01-login-page.png){ width=88% }

![Mở Start process và chọn quy trình](video-assets/fresh/02-start-process-dialog.png){ width=88% }

![Form tiếp nhận đơn OTC khi khởi tạo case](video-assets/fresh/03-start-form.png){ width=88% }

![AI Agent điều phối case thật trên version 9](video-assets/fresh/09-ai-agent-decision-slide.png){ width=92% }

![Bằng chứng case hoàn tất trên server](video-assets/fresh/07-completed-proof-slide.png){ width=92% }

# 7. Triển khai lên Cloud / VPS / Home Server

Em đã triển khai thành công Camunda BPM 7 và toàn bộ worker lên home server thông qua Docker Compose.

## 7.1. Thông tin triển khai thực tế

- Camunda Web Apps: `http://171.244.185.173:18080/camunda/`
- Engine REST: `http://171.244.185.173:18080/engine-rest`
- Mailpit UI: `http://171.244.185.173:18025/`
- SSH quản trị: `ssh ojcloud@100.103.107.56`

## 7.2. Trạng thái dịch vụ

- Container `camunda-lab1` đang ở trạng thái `healthy`
- Container `camunda-lab1-workers` đang chạy ổn định
- Container `camunda-lab1-mailpit` đang ở trạng thái `healthy`
- Quy trình cá nhân `LongChau_OTC_Lab1_Process` đang hoạt động ở version `9`

![Bằng chứng triển khai lên home server public](proof-media/proof-home-server.png){ width=92% }

# 8. Video chạy quy trình

Video demo được xuất riêng và link được ghi trong file `video.txt`.

Nội dung video thể hiện:

1. Camunda đang chạy trên server.
2. Start process instance.
3. Hoàn tất User Task.
4. AI Agent nhận và xử lý luồng tư vấn.
5. Worker nhận Service Task và complete task.
6. Hoàn tất bước giao hàng/nhận hàng.
7. Quy trình kết thúc trong lịch sử process instance.

# 9. Danh mục file nộp

Theo yêu cầu của Lab 1, bộ nộp đã chuẩn bị các file sau:

- Báo cáo `.docx`
- File quy trình `.bpmn`
- Các file Camunda Form `.form`
- Thư mục mã nguồn chứa các file `.js`
- File `video.txt` chứa link video
- Cấu hình Docker / triển khai server để chứng minh đã deploy thật

Tên file nén cuối cùng cần nộp theo format:

`24520007-DanNguyenNguyenChuong-Lab1.zip`

# 10. Kết luận

Qua Lab 1, em đã cài đặt được Camunda BPM 7, chạy được các ví dụ chính thức, thiết kế một quy trình BPMN cá nhân có đầy đủ `Camunda Form`, `XOR Gateway`, `Timer Event`, `User Task`, `Manual Task`, `Service Task`, đồng thời tích hợp thêm **AI Agent** và hệ thống external worker để tăng mức độ tự động hóa của bài làm.

Điểm quan trọng nhất của bài là quy trình không chỉ chạy local mà còn đã được triển khai và kiểm chứng trên home server public, đủ điều kiện để demo trực tiếp trước lớp.
