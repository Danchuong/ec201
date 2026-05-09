# Kịch Bản Chạy Demo Camunda Platform 7

Mục tiêu: dùng file này như runbook khi mở Camunda Platform 7 để tránh quên bước trong lúc thuyết trình hoặc chụp hình minh chứng.

## 1. Chuẩn bị trước khi chạy

Artifact cần có trong thư mục `do-an-cua-minh/camunda/`:

- `long-chau-otc-o2o-process.bpmn`
- `phan-loai-don-hang.dmn`
- `demo-data.json`

Lưu ý: `demo-data.json` là bộ dữ liệu nhập tay cho start variables và user task, không phải file import tự chạy của Camunda engine.

Kiểm tra nhanh trước khi mở Camunda:

```bash
xmllint --noout do-an-cua-minh/camunda/long-chau-otc-o2o-process.bpmn
xmllint --noout do-an-cua-minh/camunda/phan-loai-don-hang.dmn
jq . do-an-cua-minh/camunda/demo-data.json
```

## 2. Ảnh cần chụp trước khi chạy instance

1. Mở BPMN trong Camunda Modeler và chụp toàn cảnh process `LongChau_OTC_O2O_Order_Process`.
2. Chụp rõ lane: `Kenh so / OMS`, `Duoc si`, `Nha thuoc / Kho`, `Cong thanh toan`, `Giao van / CSKH`.
3. Mở DMN và chụp decision table `Decision_Classify_OTC_Order`.
4. Chụp rule quan trọng: hết hàng, thiếu một phần hàng, có toa/Rx, cần tư vấn, OTC thuần.

Nếu chỉ có thời gian chụp một instance nhiều ý nghĩa, ưu tiên `LC-002` vì case này chứng minh DMN route, user task dược sĩ và nhánh pickup. Khi thuyết trình ngắn, vẫn ưu tiên chạy `LC-001`, `LC-004`, `LC-005`.

## 3. Case LC-001: Happy path OTC giao tận nơi

Mục đích: chứng minh luồng chuẩn đi từ tiếp nhận đến hoàn tất.

Start variables:

| Variable | Value |
|---|---|
| `orderCode` | `LC-001` |
| `hasPrescription` | `false` |
| `isPrescriptionDrug` | `false` |
| `needsConsultation` | `false` |
| `stockStatus` | `in_stock` |
| `fulfillmentType` | `delivery` |

Các task cần hoàn tất:

1. `Tiep nhan yeu cau mua thuoc`: nhập biến như trên.
2. `Kiem tra ton kho va chon diem xu ly`: `stockStatus = in_stock`, `assignedStore = Long Chau Quan 7`.
3. `Xac nhan thanh toan`: `paymentMethod = cod`, `paymentStatus = pending`.
4. `Soan hang va kiem tra thuoc`: `barcodeMatched = true`, `lotExpiryOk = true`, `pharmacistFinalCheck = true`.
5. `Giao hang tan noi`: `deliveryResult = success`, `podCode = POD-LC001`.

Kết quả kỳ vọng: process kết thúc ở `Don hoan tat`.

Ảnh nên chụp: instance history hoặc màn hình thể hiện process đã đi qua nhánh giao hàng thành công.

## 4. Case LC-004: Thiếu tồn kho, mở ticket điều phối

Mục đích: chứng minh Camunda xử lý ngoại lệ tồn kho/routing, không chỉ chạy happy path.

Start variables:

| Variable | Value |
|---|---|
| `orderCode` | `LC-004` |
| `hasPrescription` | `false` |
| `isPrescriptionDrug` | `false` |
| `needsConsultation` | `false` |
| `stockStatus` | `in_stock` |
| `fulfillmentType` | `delivery` |

Các task cần hoàn tất:

1. `Tiep nhan yeu cau mua thuoc`: nhập biến như trên để DMN cho đơn đi tiếp như OTC thuần.
2. `Kiem tra ton kho va chon diem xu ly`: cập nhật `stockStatus = partial`, `assignedStore = Long Chau Binh Thanh`.
3. `Mo ticket CSKH / xu ly ngoai le`: `ticketType = stock_exception`, `ticketNote = Thieu mot SKU, CSKH lien he khach de chuyen cua hang hoac doi san pham`.

Kết quả kỳ vọng: process kết thúc ở `Dong voi ngoai le/ticket`.

Ảnh nên chụp: gateway `Du ton/SLA?` rẽ sang task mở ticket.

## 5. Case LC-005: Giao thất bại, mở ticket CSKH

Mục đích: chứng minh nhánh sau bán/khiếu nại khi giao hàng không thành công.

Start variables:

| Variable | Value |
|---|---|
| `orderCode` | `LC-005` |
| `hasPrescription` | `false` |
| `isPrescriptionDrug` | `false` |
| `needsConsultation` | `false` |
| `stockStatus` | `in_stock` |
| `fulfillmentType` | `delivery` |

Các task cần hoàn tất:

1. `Tiep nhan yeu cau mua thuoc`.
2. `Kiem tra ton kho va chon diem xu ly`: `stockStatus = in_stock`, `assignedStore = Long Chau Thu Duc`.
3. `Xac nhan thanh toan`: `paymentMethod = cod`, `paymentStatus = pending`.
4. `Soan hang va kiem tra thuoc`: cả ba trường kiểm tra là `true`.
5. `Giao hang tan noi`: `deliveryResult = refused`, `podCode` để trống.
6. `Mo ticket CSKH / xu ly ngoai le`: `ticketType = delivery_failed`, `ticketNote = Khach tu choi nhan, CSKH xac minh ly do`.

Kết quả kỳ vọng: process kết thúc ở `Dong voi ngoai le/ticket`.

Ảnh nên chụp: task `Giao hang tan noi`, gateway `Giao thanh cong?`, và task `Mo ticket CSKH / xu ly ngoai le`.

## 6. Câu nói ngắn khi demo

Mở đầu:

> Nhóm dùng Camunda Platform 7 để mô phỏng BPMS vì quy trình này không chỉ có các trạng thái xử lý đơn, mà còn có BPMN, DMN, user task, gateway và nhánh ngoại lệ.

Khi chỉ BPMN:

> BPMN này gom 9 quy trình ở Chương 7 thành một luồng end-to-end. Mỗi lane thể hiện một nhóm tác nhân chính trong vận hành OTC O2O.

Khi chỉ DMN:

> DMN tách logic phân loại đơn ra khỏi BPMN. Nhờ vậy, nếu điều kiện phân loại OTC/Rx hoặc tồn kho thay đổi, nhóm chỉ cần cập nhật decision table thay vì vẽ lại toàn bộ workflow.

Khi chạy LC-001:

> Đây là happy path: đơn OTC thuần, đủ tồn, COD, giao thành công và gửi thông điệp sau bán.

Khi chạy LC-004:

> Đây là ngoại lệ tồn kho: đơn ban đầu là OTC thuần nhưng khi kiểm tra chính thức chỉ đủ một phần hàng, nên quy trình mở ticket điều phối.

Khi chạy LC-005:

> Đây là ngoại lệ giao hàng: đơn đã được soạn và bàn giao nhưng khách từ chối nhận, nên quy trình chuyển sang CSKH thay vì đóng đơn thành công.

## 7. Lỗi cần tránh khi thuyết trình

- Không gọi Trello là demo chính.
- Không nói chung chung là Camunda 8/Web Modeler; artifact hiện tại dùng Camunda Platform 7.
- Không nói đây là quy trình nội bộ thật của FPT Long Châu; chỉ nói là mô hình học thuật dựa trên dữ liệu công khai và logic vận hành.
- Không chạy quá nhiều case nếu thời gian ngắn; ưu tiên `LC-001`, `LC-004`, `LC-005`.
- Không bỏ qua DMN, vì đây là phần thể hiện tự động hóa rõ nhất.
- Không chỉ chụp BPMN tĩnh; cần có ít nhất một ảnh task form hoặc instance/history để chứng minh mô phỏng có thể chạy.
