# Bản Thảo Report - Chương 8

Đề tài: **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

## Chương 8: Triển Khai Mô Phỏng BPMS Bằng Camunda Platform 7

### 8.1. Lý do chọn Camunda làm công cụ mô phỏng chính

Trong yêu cầu đồ án, nhóm cần triển khai quy trình trên một Workflow Management System hoặc Business Process Management System. Sau khi phân tích đặc thù đề tài, nhóm chọn **Camunda Platform 7** làm công cụ mô phỏng chính vì phiên bản này hỗ trợ trực tiếp BPMN, DMN, generated task forms và cách cấu hình business rule task phù hợp với artifact của nhóm. Điều này phù hợp với nội dung đã xây dựng ở Chương 7: quy trình có nhiều lane, gateway, data object, nhánh ngoại lệ và rule phân loại đơn hàng.

So với một board workflow đơn giản, Camunda cho phép thể hiện rõ hơn sự khác biệt giữa **workflow trạng thái** và **business process có rule tự động**. Trong mô hình của nhóm, BPMN thể hiện dòng công việc end-to-end từ tiếp nhận đơn đến giao hàng/sau bán; DMN thể hiện bảng quyết định phân loại đơn OTC/Rx, đơn cần dược sĩ hoặc đơn ngoại lệ tồn kho. Việc tách BPMN và DMN giúp quy trình dễ giải thích hơn khi thuyết trình: BPMN trả lời câu hỏi "việc gì diễn ra tiếp theo", còn DMN trả lời câu hỏi "vì sao hệ thống chọn nhánh đó".

Camunda Platform 7 cũng phù hợp với mục tiêu tự động hóa một vài nghiệp vụ. Nhóm không cần xây dựng toàn bộ hệ thống Long Châu thật, nhưng có thể mô phỏng các điểm tự động hóa như phân loại đơn, rẽ nhánh theo tồn kho, kiểm tra trạng thái thanh toán, tạo vận đơn, gửi thông điệp sau bán và mở ticket CSKH khi có ngoại lệ.

Lưu ý phạm vi công cụ: artifact của nhóm được thiết kế cho Camunda Platform 7, không phải Camunda 8 Web Modeler/SaaS. Vì vậy, khi trình bày hoặc demo, nhóm cần nói rõ môi trường sử dụng là Camunda Platform 7.

### 8.2. Phạm vi mô phỏng

Mô phỏng Camunda không vẽ lại 9 quy trình thành 9 model tách rời. Thay vào đó, nhóm xây dựng một BPMN tổng thể có các task đại diện cho 9 quy trình trong Chương 7. Cách này giúp demo gọn hơn, dễ chạy instance hơn và vẫn giữ được mạch end-to-end của core process group.

Process chính có tên: `LongChau_OTC_O2O_Order_Process`.

Decision table chính có tên: `Decision_Classify_OTC_Order`.

Các file mô phỏng được đặt trong thư mục `do-an-cua-minh/camunda/`:

| File | Nội dung |
|---|---|
| `long-chau-otc-o2o-process.bpmn` | BPMN process mô phỏng luồng bán thuốc OTC đa kênh |
| `phan-loai-don-hang.dmn` | DMN decision table phân loại đơn hàng |
| `demo-data.json` | Dữ liệu mẫu để nhập tay khi chạy các kịch bản walkthrough |
| `README.md` | Hướng dẫn mở, deploy và chụp hình minh họa |

### 8.3. BPMN process tổng thể

BPMN process được thiết kế theo các lane nội bộ chính của FPT Long Châu:

| Lane | Vai trò trong mô phỏng |
|---|---|
| Kênh số / OMS | Tiếp nhận yêu cầu, gọi DMN phân loại, dừng xử lý khi cần bổ sung |
| Dược sĩ | Kiểm tra toa và tư vấn sản phẩm |
| Nhà thuốc / Kho | Kiểm tra tồn kho, soạn hàng và kiểm thuốc |
| Cổng thanh toán | Xác nhận COD/trả trước và xử lý thanh toán thất bại |
| Giao vận / CSKH | Tạo vận đơn, giao hàng, gửi thông điệp sau bán và mở ticket ngoại lệ |

Các bước chính trong BPMN gồm:

1. `Tiep nhan yeu cau mua thuoc`.
2. `DMN phan loai OTC/Rx`.
3. `Duoc si kiem tra toa` nếu đơn có toa hoặc nghi Rx.
4. `Tu van duoc si` nếu khách cần tư vấn, thông tin chưa rõ hoặc sau khi dược sĩ duyệt toa để xác nhận sản phẩm cuối cùng.
5. `Kiem tra ton kho va chon diem xu ly`.
6. `Xac nhan thanh toan`.
7. `Soan hang va kiem tra thuoc`.
8. `Tao ma van don` hoặc `Tao ma nhan hang tai nha thuoc`.
9. `Giao hang tan noi` hoặc `Hoan tat nhan tai nha thuoc`.
10. `Gui huong dan sau ban va moi danh gia`.
11. `Mo ticket CSKH / xu ly ngoai le` nếu giao thất bại, khách từ chối nhận, hết hàng hoặc cần hỗ trợ sau bán.

Trong BPMN, nhóm sử dụng exclusive gateway để thể hiện các điểm quyết định: đơn đi kiểm tra toa hay tư vấn, tồn kho có đủ không, thanh toán hợp lệ không, khách chọn giao hàng hay nhận tại nhà thuốc, giao/nhận thành công hay phát sinh ngoại lệ.

### 8.4. DMN decision table phân loại đơn hàng

DMN được dùng ở bước `DMN phan loai OTC/Rx`. Bảng quyết định nhận các biến đầu vào:

| Input | Ý nghĩa |
|---|---|
| `hasPrescription` | Khách có tải toa thuốc hay không |
| `isPrescriptionDrug` | Giỏ hàng có SKU nghi thuộc nhóm Rx hay không |
| `needsConsultation` | Khách có nhu cầu/dấu hiệu cần dược sĩ tư vấn hay không |
| `stockStatus` | Tình trạng tồn kho sơ bộ |
| `fulfillmentType` | Giao tận nơi hay nhận tại nhà thuốc |

DMN trả về các output:

| Output | Ý nghĩa |
|---|---|
| `nextTask` | Bước tiếp theo của workflow |
| `priority` | Mức ưu tiên xử lý |
| `exceptionFlag` | Có phải nhánh ngoại lệ hay không |
| `note` | Lý do rule được áp dụng |

Các rule chính:

| Tình huống | Kết quả |
|---|---|
| `stockStatus = out_of_stock` | Chuyển ngoại lệ vì không có điểm xử lý đủ tồn |
| `stockStatus = partial` | Chuyển ngoại lệ vì tồn kho chỉ đáp ứng một phần |
| Có SKU nghi Rx | Chuyển dược sĩ kiểm tra toa/điều kiện bán |
| Có ảnh toa | Chuyển dược sĩ kiểm tra toa |
| Cần tư vấn | Chuyển dược sĩ tư vấn |
| OTC thuần, đủ tồn | Chuyển sang kiểm tra tồn kho chính thức và thanh toán |

### 8.5. Kịch bản chạy thử

Nhóm chuẩn bị năm case trong `demo-data.json` để mô phỏng cả luồng thành công, luồng cần dược sĩ và luồng ngoại lệ.

| Case | Mô tả | Kết quả kỳ vọng |
|---|---|---|
| `LC-001` | OTC thuần, giao tận nơi, COD, giao thành công | Process kết thúc ở `Don hoan tat` |
| `LC-002` | Có toa, dược sĩ duyệt, nhận tại nhà thuốc | Process kết thúc ở `Don hoan tat` |
| `LC-003` | Có toa nhưng ảnh toa mờ hoặc thiếu thông tin | Yêu cầu bổ sung và dừng xử lý |
| `LC-004` | Vitamin OTC nhưng nhà thuốc gần nhất thiếu tồn | Mở ticket điều phối/chuyển cửa hàng |
| `LC-005` | Đơn giao tận nơi nhưng khách từ chối nhận | Mở ticket CSKH và kết thúc ở nhánh ngoại lệ |

Khi thuyết trình, nhóm nên chạy hoặc trình bày ít nhất ba case. Case `LC-001` dùng để chứng minh luồng chuẩn đi từ tiếp nhận đến hoàn tất. Case `LC-004` chứng minh nhánh thiếu tồn/chuyển xử lý ngoại lệ. Case `LC-005` chứng minh hệ thống không chỉ xử lý đơn thành công mà còn có nhánh sau bán/khiếu nại.

### 8.6. Các điểm tự động hóa trong mô phỏng

Mô hình Camunda thể hiện bốn nhóm tự động hóa chính.

Thứ nhất, **tự động phân loại đơn bằng DMN**. Sau khi tiếp nhận yêu cầu, business rule task gọi decision table để xác định đơn cần đi nhánh nào. Đây là điểm tự động hóa quan trọng nhất vì nó thay thế thao tác phân loại thủ công ban đầu.

Thứ hai, **tự động rẽ nhánh bằng gateway**. Các gateway sử dụng biến như `classification.get("nextTask")`, `stockStatus`, `paymentMethod`, `paymentStatus`, `fulfillmentType`, `deliveryResult` và `pickupResult` để chuyển luồng. Nhờ vậy, một BPMN process có thể mô phỏng nhiều tình huống khác nhau.

Thứ ba, **service task mô phỏng tích hợp hệ thống**. Các task như tạo vận đơn, tạo mã nhận hàng và gửi hướng dẫn sau bán được mô phỏng bằng service task. Trong hệ thống thực, đây có thể là API gọi đối tác giao hàng, OMS, CRM hoặc hệ thống thông báo.

Thứ tư, **generated task forms cho user task**. Các user task trong BPMN có form field để nhập dữ liệu như kết quả kiểm tra toa, kết quả tư vấn, trạng thái thanh toán, kết quả giao hàng và loại ticket CSKH. Điều này giúp mô phỏng được sự phối hợp giữa hệ thống và con người.

### 8.7. Hình ảnh cần đưa vào slide/report

Khi dựng slide và report cuối, nhóm nên chụp các hình sau:

1. BPMN tổng thể trong Camunda Modeler.
2. DMN decision table `Decision_Classify_OTC_Order`.
3. Form của task `Tiep nhan yeu cau mua thuoc`.
4. Một instance thành công, ưu tiên case `LC-001`.
5. Một instance ngoại lệ tồn kho, ưu tiên case `LC-004`.
6. Một instance giao thất bại hoặc sau bán, ưu tiên case `LC-005`.
7. Sơ đồ hoặc bảng mapping giữa 9 quy trình ở Chương 7 và các task trong Camunda.

### 8.8. Hạn chế của mô phỏng

Mô phỏng Camunda trong đồ án không kết nối với hệ thống nội bộ của FPT Long Châu. Vì vậy, các biến như tồn kho, thanh toán, kết quả giao hàng và ticket CSKH được nhập thủ công hoặc mô phỏng bằng service task. File `demo-data.json` chỉ là bộ dữ liệu walkthrough để nhập start variables và complete user task, không phải file import tự chạy của Camunda engine. Điều này phù hợp với phạm vi học thuật của môn học, nhưng không thể hiện đầy đủ độ phức tạp của hệ thống thật.

Ngoài ra, một số rule nghiệp vụ như điều kiện bán thuốc kê đơn, chính sách đổi trả chi tiết, SLA giao hàng theo khu vực và quy định bảo quản thuốc chỉ được biểu diễn ở mức giả định. Khi triển khai thực tế, các rule này cần được xác minh bởi doanh nghiệp, bộ phận pháp chế và đội ngũ dược sĩ chuyên môn.

### 8.9. Kết luận chương

Việc sử dụng Camunda giúp nhóm chuyển nội dung phân tích ở Chương 7 thành một mô hình BPMS có thể mô phỏng. BPMN thể hiện luồng xử lý end-to-end, DMN thể hiện quyết định phân loại đơn, còn dữ liệu mẫu giúp kiểm tra cả luồng thành công và luồng ngoại lệ. Qua đó, nhóm chứng minh được yêu cầu của đề tài: không chỉ phân tích quy trình nghiệp vụ mà còn triển khai thử trên một hệ thống quản lý quy trình và tự động hóa một số nghiệp vụ quan trọng.
