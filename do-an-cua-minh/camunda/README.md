# Camunda Platform 7 simulation package

Mục tiêu: dùng Camunda Platform 7 làm mô phỏng BPMS chính cho đồ án EC201, thay cho hướng demo Trello trước đó.

## Artifact

| File | Vai trò |
|---|---|
| `long-chau-otc-o2o-process.bpmn` | BPMN executable process cho luồng bán thuốc OTC đa kênh, giao hàng O2O và xử lý ngoại lệ |
| `phan-loai-don-hang.dmn` | DMN decision table phân loại đơn: OTC thuần, cần kiểm tra toa/dược sĩ, hoặc ngoại lệ tồn kho |
| `demo-data.json` | Bộ dữ liệu mẫu để nhập tay khi chạy walkthrough trong Camunda Tasklist/Cockpit hoặc trình bày thủ công |

## Cách mô phỏng đề xuất

1. Mở `long-chau-otc-o2o-process.bpmn` bằng Camunda Modeler tương thích Camunda Platform 7.
2. Mở `phan-loai-don-hang.dmn` bằng Camunda Modeler tương thích Camunda Platform 7 để chụp decision table.
3. Deploy cả BPMN và DMN lên cùng một Camunda Platform 7 project/runtime.
4. Start process `LongChau_OTC_O2O_Order_Process` và nhập biến theo từng case trong `demo-data.json`.
5. Hoàn tất các user task theo `manualTaskInputs`.
6. Chụp lại:
   - BPMN tổng thể.
   - DMN rule `Decision_Classify_OTC_Order`.
   - Một process instance thành công (`LC-001` hoặc `LC-002`).
   - Một process instance ngoại lệ tồn kho (`LC-004`).
   - Một process instance giao thất bại/sau bán (`LC-005`).

## Mapping với Chương 7

| Chương 7 | Camunda element |
|---|---|
| Quy trình 1: Tiếp nhận nhu cầu | `Task_CaptureOrder` |
| Quy trình 2: Kiểm tra toa/phân loại OTC/Rx | `Task_ClassifyOrder`, `Task_ReviewPrescription` |
| Quy trình 3: Tư vấn dược sĩ | `Task_ConsultPharmacist` |
| Quy trình 4: Kiểm tra tồn kho/chọn điểm xử lý | `Task_CheckStock`, `Gateway_StockAvailable` |
| Quy trình 5: Thanh toán/tạo đơn | `Task_ConfirmPayment`, `Gateway_PaymentOk` |
| Quy trình 6: Soạn hàng/kiểm thuốc/đóng gói | `Task_PickVerifyMedicine` |
| Quy trình 7: Bàn giao giao hàng/pickup | `Task_CreateShipment`, `Task_PreparePickup` |
| Quy trình 8: Hoàn tất giao/click-and-collect | `Task_DeliverOrder`, `Task_CompletePickup` |
| Quy trình 9: Sau bán/khiếu nại | `Task_OpenAfterSalesTicket` |

## Demo cases

| Case | Mục đích |
|---|---|
| `LC-001` | Happy path OTC thuần, giao tận nơi, COD, giao thành công |
| `LC-002` | Có toa/Rx, dược sĩ duyệt, nhận tại nhà thuốc |
| `LC-003` | Toa không hợp lệ, yêu cầu bổ sung và dừng xử lý |
| `LC-004` | Thiếu tồn kho ở nhà thuốc gần nhất, mở ticket điều phối |
| `LC-005` | Giao thất bại/từ chối nhận, mở ticket CSKH sau bán |

## Điểm tự động hóa thể hiện trong mô hình

- Business rule task gọi DMN `Decision_Classify_OTC_Order`.
- Service task mô phỏng tạo vận đơn, tạo mã nhận hàng và gửi thông điệp sau bán.
- Gateway tự động rẽ nhánh theo biến quy trình: `classification.get("nextTask")`, `stockStatus`, `paymentMethod`, `paymentStatus`, `fulfillmentType`, `deliveryResult`, `pickupResult`.
- Generated task forms trong BPMN giúp nhập dữ liệu mô phỏng ngay trong Camunda.

## Ghi chú phạm vi

Đây là mô hình mô phỏng học thuật, không phải quy trình nội bộ chính thức của FPT Long Châu. Các biến như `stockStatus`, `deliveryResult`, `paymentStatus` được nhập thủ công hoặc mô phỏng service task để chứng minh logic BPMN/DMN/WFMS. File `demo-data.json` không phải file import tự chạy của engine; đây là runbook dữ liệu để nhập start variables và complete user task.
