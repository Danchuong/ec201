# Checklist nộp bài Camunda Platform 7

Mục tiêu: kiểm tra nhanh trước khi nộp bài và trước buổi thuyết trình đề tài **FPT Long Châu - bán thuốc OTC đa kênh, giao hàng O2O và xử lý sau bán**. Camunda Platform 7 là phần mô phỏng BPMS bắt buộc; Trello/Base chỉ là minh họa phụ nếu cần.

## 1. Checklist artifact cần nộp

- [ ] Report có Chương 8 về mô phỏng BPMS bằng Camunda Platform 7.
- [ ] BPMN mở được trong Camunda Modeler tương thích Platform 7: `do-an-cua-minh/camunda/long-chau-otc-o2o-process.bpmn`.
- [ ] DMN mở được trong Camunda Modeler tương thích Platform 7: `do-an-cua-minh/camunda/phan-loai-don-hang.dmn`.
- [ ] Dữ liệu demo có đủ case: `do-an-cua-minh/camunda/demo-data.json`; đây là dữ liệu nhập tay, không phải file import tự chạy.
- [ ] README hướng dẫn chạy/chụp minh chứng còn khớp với file thực tế: `do-an-cua-minh/camunda/README.md`.
- [ ] Tên process thống nhất: `LongChau_OTC_O2O_Order_Process`.
- [ ] Tên decision thống nhất: `Decision_Classify_OTC_Order`.
- [ ] Slide hoặc script thuyết trình có nhắc rõ Camunda Platform 7 mô phỏng BPMN, DMN, user task, service task, gateway và process variables.
- [ ] Không nộp Trello/Base thay cho Camunda.

## 2. Checklist ảnh minh chứng cần chụp

- [ ] BPMN tổng thể trong Camunda Modeler, thấy được các lane chính.
- [ ] DMN decision table `Decision_Classify_OTC_Order`.
- [ ] Form task `Tiep nhan yeu cau mua thuoc`.
- [ ] Form task `Kiem tra ton kho va chon diem xu ly` hoặc `Duoc si kiem tra toa`.
- [ ] Màn hình deploy/start process `LongChau_OTC_O2O_Order_Process`.
- [ ] Instance `LC-001` kết thúc thành công.
- [ ] Instance `LC-004` đi vào nhánh ngoại lệ tồn kho/ticket điều phối.
- [ ] Instance `LC-005` đi vào nhánh giao thất bại/ticket CSKH.
- [ ] Tasklist/history/audit trail thể hiện các task đã chạy, không chỉ chụp file model.
- [ ] Ảnh có tên case hoặc biến `orderCode` để thầy nhìn ra đang demo case nào.

## 3. Checklist 3 case demo bắt buộc

### `LC-001` - happy path OTC giao tận nơi

- [ ] Start variables: `hasPrescription = false`, `isPrescriptionDrug = false`, `needsConsultation = false`, `stockStatus = in_stock`, `fulfillmentType = delivery`.
- [ ] `Task_CheckStock`: nhập `stockStatus = in_stock`, có `assignedStore`.
- [ ] `Task_ConfirmPayment`: COD, `paymentStatus = pending`.
- [ ] `Task_PickVerifyMedicine`: barcode đúng, hạn dùng đạt, dược sĩ kiểm cuối đạt.
- [ ] `Task_DeliverOrder`: `deliveryResult = success`, có `podCode`.
- [ ] Kết quả kỳ vọng: process kết thúc ở `End_Completed`.
- [ ] Ý cần nói: chứng minh luồng chuẩn từ tiếp nhận đơn đến giao thành công.

### `LC-004` - ngoại lệ tồn kho/routing

- [ ] Start variables là OTC thuần, giao tận nơi, ban đầu `stockStatus = in_stock`.
- [ ] Đến `Task_CheckStock`, nhập `stockStatus = partial`.
- [ ] Có `assignedStore`, ví dụ `Long Chau Binh Thanh`.
- [ ] `Task_OpenAfterSalesTicket`: `ticketType = stock_exception`.
- [ ] Ticket note thể hiện thiếu một SKU và cần CSKH điều phối/chuyển cửa hàng/đổi sản phẩm.
- [ ] Kết quả kỳ vọng: process kết thúc ở `End_Exception`.
- [ ] Ý cần nói: chứng minh hệ thống xử lý ngoại lệ tồn kho sau bước kiểm tra thực tế.

### `LC-005` - giao thất bại và xử lý sau bán

- [ ] Start variables là OTC thuần, giao tận nơi, đủ tồn.
- [ ] `Task_CheckStock`: `stockStatus = in_stock`.
- [ ] `Task_ConfirmPayment`: COD, `paymentStatus = pending`.
- [ ] `Task_PickVerifyMedicine`: các bước kiểm thuốc đều đạt.
- [ ] `Task_DeliverOrder`: nhập `deliveryResult = refused`, để trống hoặc không dùng `podCode`.
- [ ] `Task_OpenAfterSalesTicket`: `ticketType = delivery_failed`.
- [ ] Ticket note thể hiện khách từ chối nhận và CSKH cần xác minh lý do.
- [ ] Kết quả kỳ vọng: process kết thúc ở `End_Exception`.
- [ ] Ý cần nói: chứng minh quy trình có nhánh sau bán/CSKH, không chỉ xử lý đơn thành công.

## 4. Checklist lỗi cần tránh khi thầy kiểm tra

- [ ] Không nói Camunda chỉ là hình vẽ; phải nói đây là mô phỏng BPMS bằng BPMN/DMN và có instance chạy thử.
- [ ] Không mở nhầm bằng Camunda 8 Web Modeler/SaaS rồi kỳ vọng chạy ngay; artifact đang theo Camunda Platform 7.
- [ ] Không quên deploy cả BPMN và DMN lên cùng runtime/project.
- [ ] Không sai tên process `LongChau_OTC_O2O_Order_Process`.
- [ ] Không sai tên decision `Decision_Classify_OTC_Order`.
- [ ] Không đổi tùy tiện tên biến trong demo-data, gateway và form.
- [ ] Không nói `demo-data.json` là file import tự chạy; đây là bộ dữ liệu để nhập start variables và complete user task.
- [ ] Không để `LC-004` đi thẳng happy path; case này phải đổi sang `stockStatus = partial` tại bước kiểm tra tồn kho.
- [ ] Không để `LC-005` kết thúc giao thành công; case này phải có `deliveryResult = refused`.
- [ ] Không thiếu ảnh nhánh ngoại lệ; chỉ có `LC-001` là chưa đủ.
- [ ] Không trình bày Trello/Base như công cụ chính thay Camunda.
- [ ] Không quên giải thích giới hạn: mô phỏng học thuật, chưa kết nối hệ thống thật của FPT Long Châu.
