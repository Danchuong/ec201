# Dàn Ý Slide Thuyết Trình Phần Camunda Platform 7

Đề tài: **FPT Long Châu - bán thuốc OTC đa kênh, giao hàng O2O và xử lý sau bán**

Mục tiêu phần slide: trình bày Camunda Platform 7 là mô phỏng BPMS chính, dùng **BPMN** để thể hiện luồng xử lý end-to-end và **DMN** để tự động phân loại đơn hàng. Khi demo, tập trung vào ba case: `LC-001`, `LC-004`, `LC-005`.

## Slide 1. Vai trò của Camunda Platform 7 trong đồ án

**Nội dung chính**

- Camunda Platform 7 được chọn làm công cụ mô phỏng BPMS bắt buộc cho đồ án EC201.
- Mô phỏng quy trình bán thuốc OTC đa kênh: tiếp nhận đơn, phân loại, kiểm tồn, thanh toán, giao hàng và xử lý sau bán.
- Điểm cần chứng minh: quy trình không chỉ là một board trạng thái, mà là process có luồng chạy, biến quy trình, gateway và rule tự động.

**Hình cần chèn**

- Ảnh tổng quan thư mục hoặc bộ artifact Camunda: BPMN, DMN, demo data.
- Có thể chèn thêm logo Camunda nhỏ ở góc slide nếu cần.

**Lời nói ngắn khi thuyết trình**

> Phần này dùng Camunda Platform 7 để biến quy trình đã phân tích thành một mô hình BPMS có thể mô phỏng. BPMN cho thấy các bước nghiệp vụ, còn DMN giúp hệ thống tự động chọn nhánh xử lý ban đầu.

## Slide 2. Mô hình BPMN end-to-end

**Nội dung chính**

- Process chính: `LongChau_OTC_O2O_Order_Process`.
- BPMN mô phỏng toàn bộ luồng từ lúc khách đặt thuốc đến khi hoàn tất hoặc phát sinh ngoại lệ.
- Các lane chính:
  - Kênh số / OMS.
  - Dược sĩ.
  - Nhà thuốc / Kho.
  - Cổng thanh toán.
  - Giao vận / CSKH.
- Các gateway thể hiện quyết định: có cần kiểm tra toa không, có đủ tồn không, thanh toán hợp lệ không, giao hàng hay pickup, giao thành công hay thất bại.

**Hình cần chèn**

- Ảnh BPMN tổng thể trong Camunda Modeler.
- Nên khoanh hoặc highlight business rule task `DMN phan loai OTC/Rx` và các gateway chính.

**Lời nói ngắn khi thuyết trình**

> Đây là BPMN tổng thể. Nhóm gom các quy trình chính thành một luồng end-to-end để dễ chạy demo. Mỗi lane đại diện cho một bên tham gia trong quá trình bán thuốc OTC và giao hàng O2O.

## Slide 3. DMN phân loại đơn hàng

**Nội dung chính**

- Decision table chính: `Decision_Classify_OTC_Order`.
- DMN nhận các input:
  - `hasPrescription`: khách có toa hay không.
  - `isPrescriptionDrug`: giỏ hàng có thuốc nghi Rx hay không.
  - `needsConsultation`: khách có cần dược sĩ tư vấn không.
  - `stockStatus`: tình trạng tồn kho sơ bộ.
  - `fulfillmentType`: giao tận nơi hay nhận tại nhà thuốc.
- DMN trả output:
  - `nextTask`: bước tiếp theo.
  - `priority`: mức ưu tiên.
  - `exceptionFlag`: có phải ngoại lệ không.
  - `note`: lý do rule được áp dụng.
- Ý nghĩa: tách business rule ra khỏi BPMN để dễ giải thích và dễ chỉnh rule.
- `demo-data.json` chỉ là dữ liệu nhập tay khi chạy walkthrough, không phải file import tự chạy.

**Hình cần chèn**

- Ảnh DMN decision table `Decision_Classify_OTC_Order`.
- Nếu slide chật, chỉ chèn phần input/output và vài rule tiêu biểu.

**Lời nói ngắn khi thuyết trình**

> DMN là nơi mô phỏng quyết định tự động. Thay vì để nhân viên phân loại thủ công ngay từ đầu, hệ thống đọc biến đơn hàng và quyết định đơn đi tiếp sang kiểm tồn, dược sĩ, tư vấn hay nhánh ngoại lệ.

## Slide 4. Case `LC-001` - luồng chuẩn OTC giao tận nơi

**Nội dung chính**

- Tình huống: đơn OTC thuần, đủ tồn, khách chọn giao tận nơi, COD, giao thành công.
- Đường chạy kỳ vọng:
  - Tiếp nhận yêu cầu mua thuốc.
  - DMN phân loại đơn là OTC thuần.
  - Kiểm tra tồn kho và chọn điểm xử lý.
  - Xác nhận thanh toán COD.
  - Soạn hàng và kiểm thuốc.
  - Tạo vận đơn, giao tận nơi.
  - Gửi hướng dẫn sau bán và mời đánh giá.
- Ý nghĩa demo: chứng minh happy path của quy trình bán thuốc OTC đa kênh.

**Hình cần chèn**

- Ảnh process instance `LC-001` chạy đến trạng thái hoàn tất.
- Có thể chèn thêm form task tiếp nhận đơn với các biến mẫu của `LC-001`.

**Lời nói ngắn khi thuyết trình**

> `LC-001` là luồng chuẩn nhất. Case này cho thấy khi đơn OTC đủ điều kiện, BPMN đi từ tiếp nhận đến giao hàng và hoàn tất sau bán mà không rơi vào nhánh ngoại lệ.

## Slide 5. Case `LC-004` - ngoại lệ thiếu tồn kho

**Nội dung chính**

- Tình huống: đơn OTC nhưng nhà thuốc gần nhất thiếu tồn hoặc chỉ đáp ứng một phần.
- DMN/gateway chuyển đơn sang nhánh ngoại lệ tồn kho.
- Hành động xử lý:
  - Mở ticket điều phối.
  - Chuyển cửa hàng xử lý nếu có điểm khác còn hàng.
  - Thông báo lại cho khách nếu không đảm bảo SLA.
- Ý nghĩa demo: quy trình không chỉ xử lý đơn thuận lợi, mà còn có nhánh điều phối khi tồn kho không đáp ứng.

**Hình cần chèn**

- Ảnh instance `LC-004` dừng hoặc kết thúc ở nhánh `Mo ticket CSKH / xu ly ngoai le`.
- Ảnh form `Kiem tra ton kho va chon diem xu ly` nếu có.

**Lời nói ngắn khi thuyết trình**

> `LC-004` chứng minh vai trò của BPMS trong tình huống vận hành thật: đơn vẫn là OTC nhưng thiếu tồn ở điểm gần nhất. Camunda Platform 7 giúp biểu diễn rõ điểm rẽ nhánh và trách nhiệm xử lý ngoại lệ.

## Slide 6. Case `LC-005` - giao thất bại và xử lý sau bán

**Nội dung chính**

- Tình huống: đơn đã chuyển sang giao hàng nhưng khách từ chối nhận hoặc giao thất bại.
- Gateway `Giao thanh cong?` chuyển sang nhánh sau bán/CSKH.
- Hành động xử lý:
  - Ghi nhận kết quả giao hàng.
  - Mở ticket CSKH.
  - Xác định hướng xử lý: gọi lại khách, hoàn đơn, đổi thời gian giao hoặc xử lý khiếu nại.
- Ý nghĩa demo: Camunda Platform 7 thể hiện được phần sau bán, không chỉ dừng ở bước tạo đơn.

**Hình cần chèn**

- Ảnh process instance `LC-005` đi qua task giao hàng và vào nhánh ticket CSKH.
- Ảnh form `Giao hang tan noi` hoặc `Mo ticket CSKH / xu ly ngoai le`.

**Lời nói ngắn khi thuyết trình**

> `LC-005` cho thấy phần xử lý sau bán. Khi giao hàng thất bại, process không bị bỏ ngỏ mà chuyển sang ticket CSKH để có bước xử lý tiếp theo và lưu lại lịch sử.

## Slide 7. Kết luận mô phỏng BPMN + DMN

**Nội dung chính**

- BPMN giúp mô tả rõ ai làm gì, theo thứ tự nào, và rẽ nhánh ở đâu.
- DMN giúp tự động hóa quyết định phân loại đơn hàng ban đầu.
- Ba case demo thể hiện đủ ba nhóm tình huống:
  - `LC-001`: luồng chuẩn.
  - `LC-004`: ngoại lệ tồn kho.
  - `LC-005`: ngoại lệ giao hàng/sau bán.
- Kết luận: Camunda Platform 7 đáp ứng yêu cầu mô phỏng BPMS của đồ án và liên kết được phân tích quy trình ở Chương 7 với demo thực thi ở Chương 8.

**Hình cần chèn**

- Một slide tổng hợp 3 ảnh nhỏ: BPMN tổng thể, DMN decision table, bảng demo cases.
- Có thể thêm bảng mapping ngắn giữa BPMN, DMN và ba case demo.

**Lời nói ngắn khi thuyết trình**

> Tóm lại, BPMN cho nhóm một bản đồ quy trình, DMN cho nhóm phần luật tự động, còn các case `LC-001`, `LC-004`, `LC-005` chứng minh mô hình có thể chạy được cả luồng thành công và luồng ngoại lệ.
