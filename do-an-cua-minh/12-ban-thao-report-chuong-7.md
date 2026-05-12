# Bản Thảo Report - Chương 7

Đề tài: **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

Ghi chú: Chương này là bản thảo nội dung để chuyển thành report `.docx` và sơ đồ BPMN. Các quy trình được xây dựng từ business process landscape ở Chương 6, đặc tả quy trình ở file `06-process-specs.md`, chính sách công khai của Long Châu và logic vận hành bán lẻ dược phẩm O2O. Do nhóm không có quyền truy cập hệ thống nội bộ của FPT Long Châu, các bước về OMS, CRM, POS, rule engine, OCR, routing engine hoặc tự động hóa được trình bày như mô hình học thuật/suy luận hợp lý, không khẳng định là quy trình vận hành chính thức của doanh nghiệp.

## Chương 7: Phân Tích Chi Tiết Core Process Group Được Chọn

### 7.1. Phạm vi process group

Core process group được chọn để phân tích chi tiết là **bán thuốc OTC đa kênh gắn với giao hàng O2O và xử lý dịch vụ sau bán**. Đây là nhóm quy trình nằm trong core processes của FPT Long Châu vì trực tiếp tạo giá trị cho khách hàng: khách phát sinh nhu cầu mua thuốc, được kiểm tra điều kiện bán, được tư vấn, được xử lý đơn qua nhà thuốc/kho phù hợp, nhận hàng qua giao tận nơi hoặc nhận tại nhà thuốc, và được hỗ trợ khi có phát sinh sau bán.

Điểm bắt đầu của process group là khi khách hàng phát sinh nhu cầu mua thuốc OTC qua app, website hoặc hotline. Điểm kết thúc là khi đơn hàng đã được giao/nhận thành công và các yêu cầu sau bán, nếu có, đã được xử lý bằng ticket CSKH, đổi trả, hoàn tiền, tư vấn thêm hoặc chuyển cấp xử lý.

Trong phạm vi chương này, nhóm chọn **9 quy trình chi tiết**. Số lượng này phù hợp yêu cầu môn học là chọn 5-10 quy trình trong một core process group, đồng thời đủ để thể hiện đầy đủ chuỗi nghiệp vụ từ tiếp nhận nhu cầu đến xử lý sau bán.

### 7.2. Nguyên tắc mô hình hóa BPMN

Khi chuyển các mô tả dưới đây thành BPMN, mỗi quy trình nên có start event, end event, pool/lane, activity, gateway, data object và text annotation rõ ràng. Các gateway nên được đặt dưới dạng câu hỏi nghiệp vụ, ví dụ "Thông tin đã đủ chưa?", "Đơn có Rx không?", "Khách chọn giao tận nơi hay nhận tại nhà thuốc?", "Yêu cầu đổi trả có đủ điều kiện không?".

Các quy trình có thể được vẽ thành 9 sơ đồ BPMN riêng hoặc một sơ đồ tổng thể có subprocess. Nếu vẽ riêng, đầu ra của quy trình trước cần được thể hiện như data object đầu vào của quy trình sau. Nếu vẽ tổng thể, các trạng thái như `Mới tiếp nhận`, `OTC thuần`, `Cần dược sĩ`, `Sản phẩm đã xác nhận`, `Đang soạn hàng`, `Đang giao`, `Hoàn tất`, `Giao thất bại` và `Ticket sau bán` nên được dùng làm mốc trạng thái chính.

Các lane/pool được đề xuất gồm: Khách hàng, Kênh số/Call center, OMS/POS, CRM/Chat/Call, Dược sĩ, Nhà thuốc/Kho, Đối tác giao hàng, Cổng thanh toán và CSKH. Tùy từng quy trình, nhóm chỉ cần đưa vào những lane có vai trò thực sự trong quy trình đó để tránh sơ đồ quá rối.

### 7.3. Quy trình 1: Tiếp nhận nhu cầu mua thuốc OTC đa kênh

#### Mục tiêu

Mục tiêu của quy trình là ghi nhận nhu cầu mua thuốc OTC từ app, website hoặc hotline, chuẩn hóa thông tin thành một yêu cầu xử lý có mã phiên rõ ràng và tạo đầu vào cho các bước kiểm tra chuyên môn tiếp theo. Ở bước này, hệ thống chưa nên xem đây là đơn hàng đã xác nhận, mà chỉ là một yêu cầu mua thuốc hợp lệ để kiểm tra điều kiện bán.

Quy trình cần bảo đảm khách hàng nhập đủ sản phẩm, số lượng, thông tin liên hệ và phương thức nhận hàng. Đồng thời, quy trình phải nhận diện sớm các dấu hiệu khiến đơn không còn là OTC thuần, ví dụ khách tải toa thuốc, chọn sản phẩm có khả năng thuộc nhóm Rx hoặc ghi chú triệu chứng cần dược sĩ xem thêm.

#### Tác nhân/pool-lane

- **Khách hàng**: phát sinh nhu cầu, tìm kiếm sản phẩm, nhập thông tin giao nhận hoặc gọi hotline.
- **Kênh số/Call center**: tiếp nhận yêu cầu qua app, website hoặc tổng đài; kiểm tra dữ liệu bắt buộc.
- **OMS Long Châu**: tạo mã phiên xử lý, lưu trạng thái ban đầu và chuyển yêu cầu sang bước phân loại OTC/Rx.

Trong BPMN, **Khách hàng** nên là pool ngoài; **Kênh số/Call center** và **OMS Long Châu** là các lane trong pool FPT Long Châu.

#### Dữ liệu đầu vào/data objects

- Hồ sơ khách hàng, số điện thoại, thông tin thành viên nếu có.
- Giỏ thuốc OTC gồm SKU, số lượng, đơn vị bán và giá tham khảo.
- Địa chỉ giao hàng hoặc lựa chọn nhận tại nhà thuốc.
- Lịch sử mua và địa chỉ thường dùng.
- Consent liên hệ qua điện thoại, chat, SMS hoặc thông báo ứng dụng.
- Nội dung ghi chú của khách về triệu chứng, nhu cầu sử dụng hoặc yêu cầu tư vấn.

#### Luồng xử lý

Quy trình bắt đầu khi khách hàng phát sinh nhu cầu mua thuốc OTC. Nếu khách sử dụng app hoặc website, khách tìm sản phẩm, thêm vào giỏ và nhập thông tin giao nhận. Nếu khách gọi hotline, tổng đài viên ghi nhận nhu cầu, nhập tên sản phẩm, số lượng, số điện thoại, địa chỉ và hình thức nhận hàng vào hệ thống.

Kênh tiếp nhận kiểm tra các trường bắt buộc. Với khách đã có hồ sơ thành viên, hệ thống có thể tự động điền một phần dữ liệu như số điện thoại, địa chỉ thường dùng hoặc sản phẩm đã mua trước đó. Tuy nhiên, khách vẫn cần xác nhận lại vì thuốc là nhóm hàng ảnh hưởng trực tiếp đến sức khỏe.

Nếu thông tin còn thiếu hoặc sai định dạng, hệ thống yêu cầu khách bổ sung. Ví dụ: số điện thoại không hợp lệ, địa chỉ thiếu phường/xã, chưa chọn số lượng hoặc chưa xác nhận phương thức nhận hàng. Nếu khách không bổ sung, yêu cầu được giữ ở trạng thái nháp hoặc dừng tiếp nhận.

Khi thông tin tối thiểu hợp lệ, OMS tạo mã phiên xử lý, ghi trạng thái `Mới tiếp nhận` và gắn các cờ nghiệp vụ nếu có. Nếu yêu cầu có ảnh toa thuốc, sản phẩm nghi ngờ thuộc nhóm Rx hoặc ghi chú triệu chứng nhạy cảm, OMS đánh dấu để ưu tiên kiểm tra chuyên môn ở quy trình sau.

#### Gateway/điểm quyết định

- **Khách tự đặt hay cần hotline hỗ trợ?** Nếu khách tự đặt, dữ liệu được thu trực tiếp từ app/web. Nếu khách cần hỗ trợ, tổng đài viên nhập thay và xác nhận lại.
- **Thông tin đặt hàng đã đủ chưa?** Nếu chưa đủ, quay lại bước yêu cầu bổ sung. Nếu đủ, tạo mã phiên xử lý.
- **Có dấu hiệu cần kiểm tra Rx hoặc tư vấn chuyên môn không?** Nếu có, gắn cờ kiểm tra chuyên môn. Nếu không, chuyển sang phân loại theo rule thông thường.
- **Khách đã đồng ý để Long Châu liên hệ chưa?** Nếu chưa, hệ thống cần yêu cầu consent trước khi thực hiện tương tác chủ động.

#### Đầu ra

Đầu ra là **yêu cầu mua thuốc hợp lệ** kèm mã phiên xử lý, trạng thái `Mới tiếp nhận`, dữ liệu khách hàng, giỏ thuốc, thông tin giao nhận và cờ nghiệp vụ nếu có. Đây là đầu vào trực tiếp cho quy trình kiểm tra toa thuốc và phân loại đơn OTC/Rx.

Nếu thông tin không đầy đủ và khách không bổ sung, đầu ra là yêu cầu chưa hoàn tất hoặc yêu cầu bị dừng tiếp nhận, có lý do lưu trên OMS/CRM.

#### Automation point

- Tự động điền thông tin thành viên dựa trên tài khoản hoặc số điện thoại.
- Validate số điện thoại, địa chỉ và trường bắt buộc.
- Tạo mã yêu cầu/mã phiên xử lý.
- Đẩy yêu cầu vào trạng thái `Mới tiếp nhận`.
- Gắn cờ dấu hiệu cần kiểm tra chuyên môn nếu có ảnh toa, từ khóa Rx hoặc ghi chú rủi ro.
- Gửi thông báo xác nhận đã tiếp nhận nếu khách đã đồng ý nhận liên hệ.

#### Text annotation gợi ý cho BPMN

- "Mã phiên xử lý chỉ xác nhận đã tiếp nhận nhu cầu, chưa đồng nghĩa đơn hàng đã được bán hoặc giao."
- "Nếu yêu cầu có dấu hiệu Rx, ảnh toa hoặc triệu chứng rủi ro, chuyển sang bước kiểm tra chuyên môn."
- "Thông tin liên hệ và địa chỉ cần được xác thực sớm để giảm lỗi định tuyến O2O."

### 7.4. Quy trình 2: Kiểm tra toa thuốc và phân loại đơn OTC/Rx

#### Mục tiêu

Mục tiêu của quy trình là xác định yêu cầu mua thuốc thuộc nhóm OTC thuần, có thành phần Rx, hoặc cần dược sĩ kiểm tra thêm trước khi tiếp tục. Đây là điểm kiểm soát quan trọng vì bán thuốc có ràng buộc tuân thủ và an toàn người dùng cao hơn bán lẻ thông thường.

Quy trình giúp giảm rủi ro bán sai loại thuốc, xử lý sai đơn có toa hoặc bỏ qua tín hiệu cho thấy khách hàng cần tư vấn chuyên môn. Kết quả phân loại cũng tạo dữ liệu để lưu vết lý do xử lý, phục vụ CSKH và kiểm tra chất lượng sau này.

#### Tác nhân/pool-lane

- **OMS**: nhận yêu cầu từ quy trình tiếp nhận, đối chiếu danh mục SKU và áp dụng rule phân loại.
- **Dược sĩ kiểm duyệt**: kiểm tra thủ công các trường hợp có ảnh toa, sản phẩm Rx, sản phẩm không chắc phân loại hoặc dấu hiệu cần tư vấn.
- **Khách hàng**: bổ sung ảnh toa, xác nhận thông tin, đổi sản phẩm hoặc nhận thông báo dừng xử lý nếu không đủ điều kiện.

Trong BPMN, **Khách hàng** là pool ngoài; **OMS** và **Dược sĩ kiểm duyệt** là lane trong pool FPT Long Châu.

#### Dữ liệu đầu vào/data objects

- Yêu cầu mua thuốc đã tiếp nhận.
- Ảnh toa thuốc nếu khách tải lên.
- Danh mục SKU, nhóm hàng, điều kiện bán và cảnh báo sản phẩm.
- Rule phân loại OTC/Rx.
- Checklist tuân thủ.
- Log phân loại và lý do chuyển trạng thái.

#### Luồng xử lý

OMS nhận yêu cầu mua thuốc và đọc danh sách sản phẩm trong giỏ. Hệ thống đối chiếu từng SKU với danh mục sản phẩm để kiểm tra nhóm phân loại, trạng thái còn kinh doanh, điều kiện bán và cảnh báo liên quan. Nếu khách có tải ảnh toa thuốc, ảnh được gắn với mã phiên xử lý.

Nếu có ảnh toa, hệ thống có thể dùng OCR để trích xuất thông tin cơ bản như tên thuốc, hàm lượng và số lượng. Kết quả OCR chỉ là dữ liệu hỗ trợ, không thay thế quyết định chuyên môn của dược sĩ. Nếu ảnh mờ, thiếu trang hoặc không đọc được, hệ thống yêu cầu khách bổ sung.

Rule engine phân loại yêu cầu thành ba nhóm. Nhóm thứ nhất là `OTC thuần`, tức toàn bộ sản phẩm là thuốc không kê đơn và không có cảnh báo đặc biệt. Nhóm thứ hai là `Cần dược sĩ`, gồm trường hợp có ảnh toa, có sản phẩm Rx, sản phẩm không chắc phân loại hoặc ghi chú triệu chứng cần đánh giá. Nhóm thứ ba là `Yêu cầu bổ sung/Từ chối`, áp dụng khi dữ liệu không đủ, toa không hợp lệ hoặc sản phẩm không đủ điều kiện xử lý trong luồng OTC online.

Với đơn OTC thuần, OMS chuyển sang bước tư vấn/xác nhận sản phẩm. Với đơn cần dược sĩ, hệ thống tạo task kiểm duyệt kèm dữ liệu cần xem xét. Dược sĩ có thể cho phép tiếp tục, yêu cầu khách bổ sung, đề xuất đổi sản phẩm hoặc dừng bán và khuyến nghị khách đến cơ sở y tế khi có dấu hiệu rủi ro.

#### Gateway/điểm quyết định

- **Có toa thuốc hay không?** Nếu có, kích hoạt OCR và/hoặc dược sĩ kiểm tra. Nếu không, tiếp tục đối chiếu danh mục SKU.
- **Ảnh toa có rõ và đủ thông tin không?** Nếu rõ, dùng để hỗ trợ kiểm tra. Nếu mờ hoặc thiếu, yêu cầu bổ sung.
- **Đơn là OTC hoàn toàn hay có Rx?** Nếu OTC thuần, chuyển bước. Nếu có Rx hoặc chưa chắc phân loại, chuyển dược sĩ.
- **Khách có bổ sung thông tin đúng yêu cầu không?** Nếu có, kiểm tra lại. Nếu không, dừng hoặc từ chối với lý do.
- **Dược sĩ cho phép tiếp tục hay khuyến nghị dừng bán?** Nếu tiếp tục, chuyển sang tư vấn/xác nhận. Nếu dừng, ghi lý do và thông báo cho khách.

#### Đầu ra

- Trạng thái `OTC thuần`.
- Trạng thái `Cần dược sĩ`.
- Trạng thái `Yêu cầu bổ sung/Từ chối`.
- Log lý do phân loại, rule đã áp dụng, người duyệt nếu có và thời điểm xử lý.

#### Automation point

- OCR ảnh toa để hỗ trợ đọc thông tin cơ bản.
- Rule engine phân loại OTC/Rx theo danh mục SKU.
- Tự động flag đơn cần dược sĩ xem thủ công.
- Tự động gửi yêu cầu bổ sung nếu ảnh toa hoặc thông tin chưa đạt.
- Ghi log lý do phân loại để phục vụ truy vết.
- Tạo task kiểm duyệt cho dược sĩ.

#### Text annotation gợi ý cho BPMN

- "OCR chỉ hỗ trợ đọc toa, không thay thế quyết định chuyên môn của dược sĩ."
- "Đơn có thành phần Rx hoặc thông tin chưa rõ phải được tách khỏi luồng OTC thuần."
- "Quy trình cần lưu vết lý do phân loại để phục vụ tuân thủ, CSKH và kiểm tra chất lượng."

### 7.5. Quy trình 3: Tư vấn dược sĩ và xác nhận sản phẩm phù hợp

#### Mục tiêu

Mục tiêu của quy trình là bảo đảm khách hàng được tư vấn đúng sản phẩm, đúng nhu cầu và hiểu các hướng dẫn sử dụng cơ bản trước khi đơn chuyển sang tồn kho, thanh toán và giao nhận. Với thuốc OTC, khách vẫn có thể chọn sai sản phẩm, nhầm hàm lượng, dùng trùng hoạt chất hoặc bỏ qua dấu hiệu cần đi khám.

Quy trình này không thay thế chẩn đoán y khoa. Vai trò của dược sĩ là hỏi thêm thông tin cần thiết, tư vấn cách dùng cơ bản, cảnh báo lưu ý phổ biến, đề xuất sản phẩm thay thế khi phù hợp hoặc hướng dẫn khách đến cơ sở y tế nếu có dấu hiệu rủi ro.

#### Tác nhân/pool-lane

- **Khách hàng**: cung cấp thêm thông tin về nhu cầu, đối tượng sử dụng, độ tuổi, dị ứng hoặc thuốc đang dùng nếu được hỏi.
- **Dược sĩ tư vấn**: xem kết quả phân loại, hỏi thêm thông tin, tư vấn sản phẩm và quyết định có tiếp tục bán hay không.
- **CRM/Chat/Call**: hỗ trợ giao tiếp và lưu transcript tư vấn.
- **OMS**: cập nhật danh mục sản phẩm cuối cùng và trạng thái chuyển bước.

Trong BPMN, **Khách hàng** là pool ngoài; **Dược sĩ tư vấn**, **CRM/Chat/Call** và **OMS** là lane trong pool FPT Long Châu.

#### Dữ liệu đầu vào/data objects

- Kết quả phân loại OTC/Rx.
- Phiếu tư vấn.
- Triệu chứng hoặc nhu cầu khách khai báo.
- Danh sách sản phẩm thay thế.
- Cảnh báo chống chỉ định cơ bản.
- Transcript chat/call hoặc ghi chú CRM.
- Danh mục sản phẩm khách xác nhận.

#### Luồng xử lý

Quy trình bắt đầu khi yêu cầu mua thuốc đã có kết quả phân loại. Nếu đơn là OTC thuần và thông tin rõ ràng, hệ thống có thể tạo phiếu tư vấn ngắn. Nếu đơn được gắn trạng thái `Cần dược sĩ`, CRM/OMS tạo task cho dược sĩ và đính kèm toàn bộ dữ liệu liên quan như giỏ thuốc, ảnh toa nếu có, ghi chú khách hàng và kết quả rule engine.

Dược sĩ xem thông tin ban đầu và xác định có cần hỏi thêm khách không. Với sản phẩm OTC thông dụng, dược sĩ có thể xác nhận nhanh mục đích sử dụng, đối tượng sử dụng và hướng dẫn đọc kỹ thông tin trên bao bì. Với trường hợp phức tạp hơn, dược sĩ liên hệ qua chat hoặc call để hỏi thêm triệu chứng, độ tuổi, thời gian xuất hiện triệu chứng, thuốc đang dùng, tiền sử dị ứng hoặc tình trạng đặc biệt.

Sau khi có đủ thông tin, dược sĩ đánh giá mức phù hợp của sản phẩm. Nếu sản phẩm phù hợp, dược sĩ xác nhận sản phẩm gốc và hướng dẫn cách dùng cơ bản. Nếu sản phẩm gốc chưa phù hợp, dược sĩ đề xuất sản phẩm thay thế hoặc điều chỉnh số lượng/hàm lượng theo hướng an toàn hơn. Khách cần xác nhận có chấp nhận sản phẩm thay thế hay không trước khi OMS cập nhật giỏ hàng.

Nếu dược sĩ nhận thấy khách không nên tự mua thuốc OTC, ví dụ triệu chứng kéo dài, triệu chứng nặng hoặc đối tượng sử dụng có nguy cơ cao, quy trình không tiếp tục theo hướng bán hàng thông thường. Dược sĩ ghi kết luận, khuyến nghị khách đến cơ sở y tế hoặc nhà thuốc để được hỗ trợ trực tiếp, và OMS cập nhật trạng thái dừng bán hoặc chờ bổ sung thông tin.

#### Gateway/điểm quyết định

- **Có cần dược sĩ hỏi thêm thông tin không?** Nếu có, liên hệ khách. Nếu không, xác nhận nhanh.
- **Khách có phản hồi tư vấn không?** Nếu không phản hồi, tạm dừng hoặc chuyển CSKH nhắc lại.
- **Sản phẩm gốc có phù hợp không?** Nếu phù hợp, xác nhận. Nếu không, đề xuất thay thế hoặc dừng bán.
- **Khách chấp nhận sản phẩm gốc/thay thế không?** Nếu chấp nhận, cập nhật giỏ hàng cuối cùng. Nếu không, hủy hoặc quay lại bước chọn sản phẩm.
- **Có dấu hiệu cần khuyến nghị đi khám không?** Nếu có, dừng luồng bán OTC thông thường và ghi nhận khuyến nghị.
- **Transcript tư vấn đã được lưu chưa?** Nếu chưa, CRM cần lưu trước khi đóng task.

#### Đầu ra

Đầu ra là **danh mục sản phẩm đã được khách xác nhận sau tư vấn**. Danh mục có thể giữ nguyên hoặc được điều chỉnh theo tư vấn của dược sĩ. Kèm theo đó là phiếu tư vấn, transcript hoặc ghi chú CRM.

Nếu không tiếp tục bán, đầu ra là kết quả dừng bán, yêu cầu bổ sung thông tin hoặc khuyến nghị khách đến cơ sở y tế/nhà thuốc để được hỗ trợ trực tiếp.

#### Automation point

- Gợi ý kịch bản tư vấn theo nhóm sản phẩm và trạng thái phân loại.
- Mẫu hội thoại chat/call giúp dược sĩ hỏi đủ thông tin tối thiểu.
- Nhắc disclaimer về giới hạn tư vấn.
- Gợi ý sản phẩm thay thế dựa trên nhóm sản phẩm và tồn kho sơ bộ.
- Lưu transcript vào CRM tự động.
- Cập nhật giỏ hàng cuối cùng khi khách xác nhận.
- Tạo cảnh báo dừng bán/chuyển khám nếu dược sĩ đánh dấu rủi ro.

#### Text annotation gợi ý cho BPMN

- "Tư vấn dược sĩ không thay thế chẩn đoán y khoa; trường hợp rủi ro cần khuyến nghị khách đến cơ sở y tế."
- "Sản phẩm thay thế chỉ được cập nhật vào đơn khi khách hàng đã xác nhận."
- "Transcript tư vấn cần được lưu vào CRM để phục vụ truy vết, CSKH và xử lý sau bán."

### 7.6. Quy trình 4: Kiểm tra tồn kho và chọn điểm xử lý đơn

#### Mục tiêu

Mục tiêu của quy trình là xác định nhà thuốc, kho hoặc hub phù hợp nhất để xử lý đơn hàng OTC đã được xác nhận về mặt sản phẩm. Quy trình cần bảo đảm có đủ hàng, điểm xử lý phù hợp với địa chỉ hoặc lựa chọn nhận hàng của khách, và thời gian xử lý không vượt quá cam kết dịch vụ.

Trong mô hình O2O, kiểm tra tồn kho không chỉ là còn hay hết hàng. Hệ thống cần xem số lượng khả dụng, lô hàng, hạn dùng, điều kiện bảo quản, khoảng cách đến khách hàng, năng lực xử lý tại nhà thuốc và mức ưu tiên của đơn.

#### Tác nhân/pool-lane

- **Khách hàng**: cung cấp địa chỉ nhận hàng hoặc lựa chọn nhận tại nhà thuốc.
- **OMS Long Châu**: kiểm tra tồn kho và đề xuất điểm xử lý.
- **Nhà thuốc gần khách hàng**: xác nhận khả năng chuẩn bị đơn từ tồn kho tại cửa hàng.
- **Kho/Hub**: hỗ trợ xử lý khi nhà thuốc gần nhất thiếu hàng.
- **Dược sĩ cửa hàng**: xác nhận điều kiện hàng hóa nếu cần kiểm tra chuyên môn trước khi soạn.

Trong BPMN, **Khách hàng** là pool ngoài; **OMS**, **Nhà thuốc**, **Kho/Hub** và **Dược sĩ cửa hàng** là lane trong pool FPT Long Châu.

#### Dữ liệu đầu vào/data objects

- Danh sách SKU OTC đã được khách xác nhận.
- Số lượng cần mua theo từng SKU.
- Dữ liệu tồn kho real-time tại nhà thuốc/kho/hub.
- Thông tin lô hàng và hạn dùng.
- Địa chỉ giao hàng hoặc nhà thuốc khách chọn.
- SLA giao hàng hoặc thời gian hẹn nhận.
- Danh sách đơn ưu tiên.
- Trạng thái tư vấn dược sĩ từ quy trình trước.

#### Luồng xử lý

Sau khi sản phẩm được xác nhận, OMS kích hoạt bước kiểm tra tồn kho. Hệ thống tra cứu các điểm bán hoặc điểm xử lý gần địa chỉ khách hàng. Với đơn nhận tại nhà thuốc, hệ thống ưu tiên điểm khách đã chọn. Với đơn giao tận nơi, hệ thống ưu tiên điểm đủ hàng, gần khách và có khả năng bàn giao cho giao nhận trong thời gian phù hợp.

OMS đối chiếu từng SKU với tồn kho khả dụng. Tồn kho khả dụng là lượng hàng có thể bán sau khi loại trừ hàng đã giữ cho đơn khác, hàng chưa đủ điều kiện bán, hàng gần hết hạn theo ngưỡng kiểm soát hoặc hàng đang kiểm tra. Nếu nhà thuốc gần nhất có đủ toàn bộ SKU, hệ thống đề xuất điểm đó làm điểm xử lý chính và giữ tồn kho tạm thời.

Nếu điểm gần nhất chỉ có một phần hàng, OMS đánh giá phương án xử lý ngoại lệ: tìm điểm khác có đủ hàng, chuyển xử lý sang kho/hub, tách đơn nếu chính sách cho phép hoặc thông báo thiếu hàng cho khách. Với đơn thuốc OTC, tách đơn cần cân nhắc vì có thể tăng chi phí giao hàng, kéo dài thời gian nhận và làm khách khó theo dõi.

Khi tìm được điểm xử lý phù hợp, OMS ghi nhận nhà thuốc/kho chịu trách nhiệm, khóa tạm thời số lượng hàng tương ứng và chuyển đơn sang bước xác nhận thanh toán. Nếu không có điểm nào đáp ứng SLA, hệ thống tạo trạng thái ngoại lệ để nhân viên liên hệ khách, đề xuất sản phẩm thay thế, hẹn thời gian khác hoặc hủy phần hàng không đáp ứng.

#### Gateway/điểm quyết định

- **Nhà thuốc gần nhất có đủ hàng không?** Nếu có, chọn điểm đó và giữ tồn tạm thời. Nếu không, kiểm tra điểm thay thế.
- **Có điểm xử lý khác đáp ứng đủ SKU và SLA không?** Nếu có, chuyển routing. Nếu không, xử lý nhánh thiếu tồn kho.
- **Đơn có cần tách đơn hoặc chuyển kho không?** Nếu phù hợp, tạo nhiều tác vụ xử lý. Nếu không, thông báo lại cho khách.
- **Khách chọn giao hàng hay nhận tại nhà thuốc?** Nếu giao hàng, cần thuận tiện bàn giao giao nhận. Nếu nhận tại nhà thuốc, cần khớp điểm khách có thể đến.
- **Hàng có đạt yêu cầu lô và hạn dùng không?** Nếu không đạt, loại khỏi tồn kho khả dụng và tìm lô/SKU khác.

#### Đầu ra

- Điểm xử lý đơn được chốt: nhà thuốc, kho hoặc hub.
- Tồn kho được giữ tạm thời cho các SKU trong đơn.
- Đơn sẵn sàng chuyển sang xác nhận thanh toán.
- Phiếu ngoại lệ nếu thiếu tồn kho, cần thay thế, chuyển cửa hàng hoặc xác nhận lại với khách.

#### Automation point

- Routing engine chọn điểm xử lý dựa trên khoảng cách, tồn kho, SLA và hình thức nhận hàng.
- Giữ tồn tạm thời để tránh bán trùng trong lúc chờ thanh toán.
- Cảnh báo thiếu tồn kho khi không có điểm xử lý đáp ứng.
- Tạo task bổ sung hàng hoặc chuyển cửa hàng.
- Gợi ý phương án thay thế dựa trên nhóm sản phẩm OTC tương đương, nhưng chỉ áp dụng sau khi có xác nhận phù hợp.

#### Text annotation gợi ý cho BPMN

- "Nếu hàng tạm hết, thời gian giao có thể kéo dài; hệ thống hoặc nhân viên cần thông báo lại cho khách hàng."
- "Tồn kho khả dụng cần loại trừ hàng đã giữ, hàng không đạt hạn dùng và hàng đang kiểm tra."
- "Routing O2O phải xét đồng thời tồn kho, khoảng cách và SLA."

### 7.7. Quy trình 5: Xác nhận thanh toán và tạo đơn hàng

#### Mục tiêu

Mục tiêu của quy trình là chốt phương thức thanh toán, xác nhận nghĩa vụ thanh toán của khách hàng và tạo sales order chính thức. Sau bước này, yêu cầu mua thuốc trở thành đơn hàng có mã, có thông tin thanh toán, có điểm xử lý và đủ cơ sở để chuyển sang soạn hàng.

Quy trình cần hỗ trợ nhiều tình huống: khách thanh toán trước qua kênh số, khách chọn COD, khách dùng khuyến mãi/điểm thành viên hoặc gặp lỗi thanh toán và cần thử lại. Quy trình cũng cần tránh chuyển đơn sang soạn hàng khi thanh toán trả trước chưa được xác nhận.

#### Tác nhân/pool-lane

- **Khách hàng**: chọn phương thức thanh toán, kiểm tra tổng tiền và thực hiện thanh toán nếu trả trước.
- **Kênh số/giao diện đặt hàng**: hiển thị sản phẩm, phí giao hàng, ưu đãi, tổng tiền và trạng thái thanh toán.
- **Cổng thanh toán/COD**: xử lý giao dịch trả trước hoặc ghi nhận lựa chọn thu tiền khi giao.
- **OMS/POS Long Châu**: tạo sales order, cập nhật trạng thái thanh toán và chuyển đơn sang soạn hàng.
- **Nhà thuốc/kho xử lý**: nhận đơn đã xác nhận để chuẩn bị soạn hàng.

Trong BPMN, **Khách hàng** và **Cổng thanh toán** là các pool ngoài; **Kênh số**, **OMS/POS** và **Nhà thuốc/kho xử lý** là lane trong pool FPT Long Châu.

#### Dữ liệu đầu vào/data objects

- Thông tin đơn hàng đã có điểm xử lý.
- Danh sách SKU, số lượng, đơn giá và tổng tiền.
- Phí giao hàng hoặc chính sách miễn phí nếu áp dụng.
- Mã khuyến mãi, điểm thành viên hoặc ưu đãi.
- Phương thức thanh toán: COD, ví điện tử, thẻ hoặc QR.
- Kết quả xác nhận từ cổng thanh toán.
- Biên nhận thanh toán hoặc trạng thái chờ thu COD.
- Thông tin khách hàng và địa chỉ nhận hàng.

#### Luồng xử lý

Sau khi điểm xử lý và tồn kho tạm thời đã được chốt, hệ thống chuyển đơn sang bước xác nhận thanh toán. Kênh số hiển thị lại sản phẩm, số lượng, giá bán, phí giao hàng, ưu đãi, tổng tiền và hình thức nhận hàng. Khách kiểm tra thông tin và chọn phương thức thanh toán.

Nếu khách chọn COD, OMS ghi nhận trạng thái thanh toán là chờ thu khi giao hàng. Đơn COD vẫn có thể tạo sales order vì nghĩa vụ thanh toán sẽ được xử lý ở bước giao hàng. Hệ thống cần lưu rõ số tiền cần thu, điểm thu và trách nhiệm đối soát.

Nếu khách chọn trả trước, hệ thống gửi yêu cầu giao dịch đến cổng thanh toán. Trong thời gian chờ phản hồi, đơn ở trạng thái chờ thanh toán. Khi cổng thanh toán phản hồi thành công, OMS ghi nhận biên nhận, cập nhật trạng thái đã thanh toán và tạo sales order. Nếu thanh toán thất bại, hệ thống cho phép khách thử lại, đổi phương thức hoặc hủy đơn trong giới hạn thời gian giữ tồn.

Trước khi chuyển sang soạn hàng, OMS kiểm tra lại điều kiện tối thiểu: đơn có mã, có điểm xử lý, tồn kho còn được giữ, phương thức thanh toán hợp lệ và không có cờ cần xác minh thêm. Nếu đạt, đơn chuyển sang `Đang soạn hàng`. Nếu có bất thường như thanh toán chưa xác nhận hoặc tồn kho tạm hết hạn, đơn chuyển trạng thái treo để xử lý thủ công.

#### Gateway/điểm quyết định

- **Khách chọn COD hay trả trước?** Nếu COD, ghi nhận số tiền cần thu. Nếu trả trước, gọi cổng thanh toán.
- **Thanh toán trả trước thành công hay thất bại?** Nếu thành công, tạo sales order. Nếu thất bại, cho thử lại, đổi phương thức hoặc hủy.
- **Khuyến mãi/điểm thành viên còn hợp lệ không?** Nếu không, tính lại tổng tiền và yêu cầu khách xác nhận.
- **Đơn có cần xác minh thêm không?** Nếu có cờ bất thường, chuyển kiểm tra thủ công.
- **Thời gian giữ tồn còn hiệu lực không?** Nếu hết hiệu lực, quay lại kiểm tra tồn kho.

#### Đầu ra

- Sales order đã được tạo trên OMS/POS.
- Mã đơn hàng và mã xử lý nội bộ.
- Trạng thái thanh toán: đã thanh toán, chờ thu COD, thất bại, bị treo hoặc bị hủy.
- Biên nhận thanh toán nếu khách trả trước.
- Đơn đủ điều kiện chuyển sang `Đang soạn hàng`.

#### Automation point

- Tự động tính tổng tiền gồm giá bán, phí giao hàng, mã khuyến mãi và điểm thành viên.
- Gọi cổng thanh toán và nhận webhook/callback kết quả giao dịch.
- Retry thanh toán trong giới hạn giữ tồn.
- Tự động tạo sales order khi thanh toán hợp lệ hoặc COD được xác nhận.
- Tự động chuyển trạng thái sang `Đang soạn hàng` khi đủ điều kiện.
- Cảnh báo đơn treo nếu thanh toán chưa xác nhận, tồn kho hết thời gian giữ hoặc cần xác minh thủ công.

#### Text annotation gợi ý cho BPMN

- "Đơn trả trước chỉ được chuyển sang soạn hàng sau khi hệ thống nhận xác nhận thanh toán thành công."
- "Đơn COD cần lưu rõ số tiền thu hộ để đối soát sau giao hàng."
- "Nếu thời gian giữ tồn hết hiệu lực, đơn phải quay lại bước kiểm tra tồn kho."

### 7.8. Quy trình 6: Soạn hàng, kiểm tra thuốc và đóng gói

#### Mục tiêu

Mục tiêu của quy trình là chuẩn bị kiện hàng đúng SKU, đúng số lượng, đúng lô, đúng hạn dùng và phù hợp với hướng dẫn sử dụng trước khi bàn giao cho giao nhận hoặc chờ khách đến nhận tại nhà thuốc. Đây là bước chuyển đơn từ dữ liệu trên hệ thống sang sản phẩm vật lý nên cần kiểm soát chính xác cao.

Sai sót ở bước soạn hàng có thể ảnh hưởng trực tiếp đến sức khỏe người dùng và uy tín của nhà thuốc. Vì vậy, quy trình cần kết hợp thao tác của nhân viên với kiểm tra cuối của dược sĩ hoặc nhân sự được phân quyền.

#### Tác nhân/pool-lane

- **Nhân viên nhà thuốc/kho**: nhận pick list, lấy hàng, quét mã và đóng gói.
- **Dược sĩ kiểm tra cuối**: đối chiếu tên sản phẩm, hàm lượng, dạng dùng, hạn dùng và lưu ý sử dụng.
- **POS/OMS Long Châu**: cung cấp pick list, ghi nhận barcode, lot-expiry và trạng thái đơn.
- **Khách hàng**: nhận thông báo khi đơn sẵn sàng giao hoặc sẵn sàng nhận tại nhà thuốc.
- **Đơn vị giao nhận/quầy nhận hàng**: nhận kiện hàng ở quy trình kế tiếp.

Trong BPMN, **Khách hàng** và **Đơn vị giao nhận** là pool ngoài khi có tương tác; **Nhân viên nhà thuốc/kho**, **Dược sĩ kiểm tra cuối**, **POS/OMS** và **Quầy nhận hàng** là lane trong pool FPT Long Châu.

#### Dữ liệu đầu vào/data objects

- Sales order đã xác nhận.
- Pick list theo từng SKU và số lượng.
- Phiếu kiểm thuốc/checklist kiểm tra cuối.
- Batch/lot và hạn dùng của từng sản phẩm.
- Barcode sản phẩm.
- Tem đơn hàng và mã đơn.
- Hướng dẫn sử dụng hoặc lưu ý tư vấn.
- Hình thức hoàn tất: giao tận nơi hoặc nhận tại nhà thuốc.

#### Luồng xử lý

Khi đơn chuyển sang `Đang soạn hàng`, POS/OMS gửi pick list đến nhà thuốc hoặc kho được phân công. Nhân viên lấy đúng SKU theo số lượng yêu cầu và quét barcode từng sản phẩm để đối chiếu với đơn. Nếu barcode không khớp, hệ thống cảnh báo ngay để tránh đưa nhầm sản phẩm hoặc nhầm quy cách vào kiện hàng.

Sau khi lấy hàng, nhân viên kiểm tra lô hàng và hạn dùng. Sản phẩm cần còn đủ thời gian sử dụng hợp lý cho khách. Nếu lô hàng không đạt ngưỡng kiểm soát, nhân viên chọn lô khác hoặc báo ngoại lệ để hệ thống tìm phương án thay thế. Thông tin lot-expiry cần được ghi nhận để truy xuất khi có đổi trả, phản ánh chất lượng hoặc yêu cầu sau bán.

Dược sĩ hoặc nhân sự được phân quyền thực hiện kiểm tra cuối. Nội dung kiểm tra gồm tên sản phẩm, hàm lượng, dạng dùng, số lượng, hướng dẫn sử dụng, lưu ý an toàn cơ bản và tính phù hợp với kết quả tư vấn. Nếu phát hiện sai lệch, đơn quay lại bước soạn hàng. Nếu đạt, dược sĩ xác nhận phiếu kiểm thuốc.

Sau khi kiểm tra đạt, nhân viên đóng gói sản phẩm, gắn tem đơn hàng, mã đơn, thông tin người nhận và cảnh báo cần thiết. Với đơn nhận tại nhà thuốc, kiện hàng được đặt ở khu vực chờ nhận. Với đơn giao tận nơi, kiện hàng chuyển sang bước bàn giao cho đơn vị giao nhận.

#### Gateway/điểm quyết định

- **Soạn đủ hàng hay thiếu hàng?** Nếu thiếu, tạo phiếu ngoại lệ và quay lại kiểm tra tồn kho hoặc liên hệ khách.
- **Barcode có khớp pick list không?** Nếu không, nhân viên phải đổi đúng sản phẩm trước khi đóng gói.
- **Lô hàng và hạn dùng có đạt yêu cầu không?** Nếu không đạt, thay batch/SKU hoặc xử lý ngoại lệ.
- **Kiểm tra cuối có đạt không?** Nếu không đạt, quay lại soạn hàng hoặc xin xác nhận chuyên môn.
- **Đơn giao hàng hay nhận tại nhà thuốc?** Nếu giao hàng, in tem giao nhận. Nếu nhận tại nhà thuốc, tạo trạng thái sẵn sàng nhận.

#### Đầu ra

- Kiện hàng đóng gói đạt chuẩn, sẵn sàng giao hoặc sẵn sàng nhận tại nhà thuốc.
- Phiếu kiểm thuốc/checklist đã hoàn thành.
- Dữ liệu barcode, batch/lot và hạn dùng được ghi nhận.
- Trạng thái đơn `Chờ bàn giao giao hàng` hoặc `Sẵn sàng nhận tại nhà thuốc`.
- Phiếu ngoại lệ nếu thiếu hàng, sai SKU, sai lô, sản phẩm không đạt kiểm tra hoặc cần xử lý lại.

#### Automation point

- Quét barcode bắt buộc để đối chiếu sản phẩm thực tế với pick list.
- Đối chiếu lot-expiry để cảnh báo hàng không đạt ngưỡng hạn dùng.
- Checklist điện tử bắt buộc trước khi đóng gói.
- In tem đơn hàng tự động sau khi kiểm tra cuối đạt.
- Cập nhật trạng thái đơn khi kiện hàng đóng gói xong.
- Lưu vết người thực hiện và thời điểm kiểm tra.

#### Text annotation gợi ý cho BPMN

- "Sản phẩm chỉ được đóng gói sau khi barcode, lot-expiry và checklist kiểm tra cuối đạt yêu cầu."
- "Dữ liệu lot-expiry cần được lưu để truy xuất khi có đổi trả hoặc phản ánh chất lượng."
- "Nếu thiếu hàng ở bước soạn, quy trình phải quay lại kiểm tra tồn kho hoặc liên hệ khách."

### 7.9. Quy trình 7: Bàn giao giao hàng hoặc chuẩn bị nhận tại nhà thuốc

#### Mục tiêu

Mục tiêu của quy trình là chuyển đơn hàng đã soạn, kiểm tra và đóng gói sang giai đoạn giao nhận. Đây là điểm handoff giữa nhà thuốc/kho xử lý đơn và đối tác giao hàng hoặc quầy nhận hàng. Nếu bàn giao không rõ ràng, đơn có thể bị chậm, thất lạc, sai trạng thái hoặc khách không nhận được thông tin chính xác.

#### Tác nhân/pool-lane

- **Nhà thuốc/kho xử lý**: kiểm tra kiện hàng, tạo manifest bàn giao và chuyển hàng cho shipper hoặc khu vực chờ nhận.
- **Đơn vị giao hàng/shipper**: tiếp nhận kiện hàng, xác nhận mã vận đơn và cập nhật trạng thái lấy hàng.
- **Khách hàng**: nhận thông báo giao hàng hoặc mã nhận hàng tại nhà thuốc.
- **OMS/CRM Long Châu**: lưu trạng thái đơn, gửi thông báo, đồng bộ tracking và ghi nhận thời gian bàn giao.

Trong BPMN, **Khách hàng** và **Đơn vị giao hàng/shipper** là pool ngoài; **Nhà thuốc/kho xử lý** và **OMS/CRM Long Châu** là lane trong pool FPT Long Châu.

#### Dữ liệu đầu vào/data objects

- Đơn hàng đã đóng gói.
- Phiếu soạn hàng và phiếu kiểm tra thuốc.
- Manifest bàn giao.
- Mã vận đơn hoặc mã nhận hàng tại nhà thuốc.
- OTP nhận hàng nếu có.
- Thông tin khách hàng và số điện thoại.
- Địa chỉ giao hàng hoặc nhà thuốc nhận hàng.
- Thời gian hẹn giao/nhận.
- Trạng thái thanh toán, đặc biệt với đơn COD.

#### Luồng xử lý

Quy trình bắt đầu khi nhà thuốc/kho xác nhận đơn đã được đóng gói đạt yêu cầu. OMS chuyển đơn sang trạng thái chờ bàn giao. Từ đây, quy trình tách thành hai hướng tùy phương thức nhận hàng.

Nếu khách chọn giao tận nơi, nhân viên kiểm tra lại địa chỉ, số điện thoại, hình thức thanh toán và thời gian giao dự kiến. Hệ thống tạo mã vận đơn hoặc gọi API đối tác giao hàng. Sau khi có mã vận đơn, nhân viên xác nhận nhãn giao hàng, đưa kiện hàng vào khu vực chờ shipper và tạo manifest bàn giao. Khi shipper đến, nhân viên đối chiếu mã đơn, mã vận đơn, số kiện và tình trạng bao bì. Nếu khớp, shipper xác nhận lấy hàng, OMS cập nhật trạng thái `Đang giao` và CRM gửi tracking cho khách.

Nếu khách chọn nhận tại nhà thuốc, gói hàng được đưa vào khu vực chờ nhận. Hệ thống tạo mã nhận hàng hoặc OTP, ghi nhận thời gian giữ đơn và gửi thông báo đơn đã sẵn sàng. Khi khách đến, việc xác minh và bàn giao thực tế được xử lý ở quy trình tiếp theo.

Nếu shipper không đến đúng thời gian, hệ thống ghi nhận ngoại lệ và kích hoạt nhắc việc cho nhà thuốc hoặc điều phối. Tùy mức độ trễ, quy trình có thể tiếp tục chờ, gọi lại đối tác giao hàng, đổi đối tác hoặc liên hệ khách để cập nhật thời gian. Với click-and-collect, nếu khách không đến trong thời gian giữ đơn, quy trình chuyển sang nhánh theo dõi quá hạn ở quy trình hoàn tất giao/nhận.

#### Gateway/điểm quyết định

- **Khách chọn giao tận nơi hay nhận tại nhà thuốc?** Gateway tách luồng giao hàng và click-and-collect.
- **Đơn vị giao hàng nhận đơn đúng hạn không?** Nếu không, tạo ngoại lệ điều phối lại.
- **Thông tin bàn giao có khớp không?** Nếu mã vận đơn, số kiện hoặc bao bì không khớp, dừng bàn giao và kiểm tra lại.
- **Đơn có COD không?** Nếu có, thông tin thu hộ phải được chuyển rõ cho shipper.
- **OTP/thông báo nhận hàng đã gửi thành công chưa?** Nếu thất bại, hệ thống retry hoặc chuyển CSKH liên hệ thủ công.

#### Đầu ra

- Đơn giao tận nơi ở trạng thái `Đang giao`.
- Đơn click-and-collect ở trạng thái `Sẵn sàng nhận tại nhà thuốc`.
- Ngoại lệ bàn giao nếu shipper chưa nhận, sai mã vận đơn, sai số kiện, không gửi được thông báo hoặc cần đổi lịch giao.
- Log thời điểm bàn giao, người thực hiện, mã vận đơn/mã nhận hàng và ghi chú ngoại lệ.

#### Automation point

- Gọi API đối tác giao hàng để tạo mã vận đơn và lấy thời gian giao dự kiến.
- Sinh manifest bàn giao theo ca, theo nhà thuốc hoặc theo đối tác.
- Gửi OTP, SMS, push notification hoặc tin nhắn app cho khách.
- Cập nhật trạng thái từ `Đã đóng gói` sang `Đang giao` hoặc `Sẵn sàng nhận tại nhà thuốc`.
- Cảnh báo nếu shipper chưa nhận đơn sau một ngưỡng thời gian.
- Đồng bộ tracking giữa OMS, CRM và kênh khách hàng.

#### Text annotation gợi ý cho BPMN

- "Đây là điểm handoff giữa nhà thuốc/kho và giao vận hoặc quầy nhận hàng; mọi bàn giao cần có mã đơn, thời điểm và người xác nhận."
- "Khách nhận thông báo hẹn giao hoặc mã nhận hàng tùy hình thức giao tận nơi/click-and-collect."
- "Nếu shipper không nhận đúng hạn, quy trình chuyển sang nhánh ngoại lệ để điều phối lại."

### 7.10. Quy trình 8: Hoàn tất giao hàng/click-and-collect và xác nhận sau bán

#### Mục tiêu

Mục tiêu của quy trình là xác nhận khách đã nhận đúng hàng, xử lý thu COD nếu có, cập nhật bằng chứng giao nhận và đóng vòng đời đơn hàng ở mức vận hành. Đây là bước biến trạng thái `Đang giao` hoặc `Sẵn sàng nhận tại nhà thuốc` thành kết quả cuối: giao thành công, nhận tại nhà thuốc thành công, giao thất bại, khách từ chối nhận hoặc đơn cần hoàn về.

Quy trình cũng kích hoạt thông điệp sau bán như hướng dẫn sử dụng cơ bản, kênh hỗ trợ dược sĩ/CSKH và đánh giá trải nghiệm.

#### Tác nhân/pool-lane

- **Shipper/đơn vị giao hàng**: giao hàng tận nơi, xác nhận OTP/POD, thu COD nếu có và cập nhật kết quả giao.
- **Quầy nhận tại nhà thuốc**: xác minh khách đến nhận, đối chiếu OTP/mã đơn, bàn giao hàng và cập nhật trạng thái.
- **Khách hàng**: nhận hàng, kiểm tra sơ bộ, xác nhận OTP hoặc ký nhận, thanh toán COD nếu có.
- **OMS/CRM Long Châu**: cập nhật trạng thái cuối, lưu bằng chứng giao nhận, kích hoạt tin nhắn sau bán.
- **CSKH**: liên hệ khách khi vắng mặt, từ chối nhận, đánh giá thấp hoặc cần tư vấn thêm.

Trong BPMN, **Khách hàng** và **Shipper/đơn vị giao hàng** là pool ngoài; **Quầy nhận tại nhà thuốc**, **OMS/CRM Long Châu** và **CSKH** là lane trong pool FPT Long Châu.

#### Dữ liệu đầu vào/data objects

- Đơn hàng ở trạng thái `Đang giao` hoặc `Sẵn sàng nhận tại nhà thuốc`.
- Mã vận đơn hoặc mã nhận hàng.
- OTP/POD.
- Ảnh bằng chứng giao hàng hoặc chữ ký điện tử nếu có.
- Biên nhận COD.
- Trạng thái thanh toán trước hoặc thu hộ.
- Thời điểm hoàn tất giao/nhận.
- Hướng dẫn sử dụng hoặc nội dung tư vấn sau bán.
- Đánh giá dịch vụ của khách hàng.

#### Luồng xử lý

Với giao tận nơi, shipper di chuyển đến địa chỉ khách hàng theo thông tin vận đơn. Trước khi giao, shipper có thể gọi xác nhận hoặc hệ thống gửi thông báo nhắc khách chuẩn bị nhận hàng. Khi gặp khách, shipper đối chiếu thông tin người nhận, yêu cầu OTP hoặc xác nhận nhận hàng, sau đó bàn giao gói hàng. Nếu đơn COD, shipper thu tiền theo số tiền hệ thống ghi nhận, tạo biên nhận và cập nhật trạng thái thu hộ.

Sau khi khách nhận hàng, shipper cập nhật ePOD gồm thời điểm giao, ảnh xác nhận, chữ ký điện tử hoặc OTP. OMS nhận kết quả từ đối tác giao hàng và chuyển đơn sang `Hoàn tất`. CRM kích hoạt thông điệp sau bán như hướng dẫn sử dụng cơ bản, lời nhắc đọc kỹ thông tin trên bao bì, kênh liên hệ dược sĩ/CSKH và yêu cầu đánh giá.

Với click-and-collect, khách đến nhà thuốc đã chọn. Nhân viên quầy tra cứu mã đơn hoặc số điện thoại, yêu cầu OTP nếu có, đối chiếu tên khách, sản phẩm và trạng thái thanh toán. Nếu hợp lệ, nhân viên bàn giao hàng. Nếu khách cần hỏi thêm về cách dùng, dược sĩ tại nhà thuốc tư vấn ngắn trước khi khách rời quầy. Sau đó POS/OMS cập nhật `Hoàn tất nhận tại nhà thuốc`.

Nếu giao hàng không thành công vì khách vắng mặt, sai địa chỉ, không liên hệ được hoặc khách hẹn lại, hệ thống cập nhật lý do thất bại. CSKH hoặc đối tác giao hàng liên hệ khách để xác nhận có giao lại hay không. Nếu khách đồng ý, đơn được đặt lịch giao lại. Nếu khách từ chối nhận hoặc quá số lần giao theo quy định, đơn chuyển sang hoàn về và có thể tạo ticket hủy/hoàn tiền.

Với click-and-collect, nếu khách không đến nhận trong thời gian giữ đơn, OMS nhắc khách trước khi quá hạn. Sau thời gian quá hạn, nhà thuốc có thể chuyển đơn sang trạng thái chưa nhận/quá hạn, giải phóng tồn kho hoặc chuyển sang hủy/hoàn tiền tùy trạng thái thanh toán.

#### Gateway/điểm quyết định

- **Giao tận nơi hay nhận tại nhà thuốc?** Gateway xác định tác nhân hoàn tất giao nhận.
- **Khách có mặt và xác nhận được danh tính không?** Nếu không, chuyển nhánh giao thất bại hoặc hẹn lại.
- **OTP/POD hợp lệ không?** Nếu không, yêu cầu xác minh lại.
- **Đơn có COD không?** Nếu có, cần thu tiền và ghi nhận biên nhận trước khi hoàn tất.
- **Khách nhận hàng hay từ chối nhận?** Nếu từ chối, ghi lý do và chuyển hoàn về/ticket xử lý.
- **Đơn click-and-collect có quá thời gian giữ không?** Nếu quá hạn, tạo nhắc việc hoặc ngoại lệ.
- **Sau giao có đánh giá xấu hoặc yêu cầu hỗ trợ không?** Nếu có, tạo ticket CSKH ở quy trình sau.

#### Đầu ra

- Đơn hoàn tất giao tận nơi, có bằng chứng giao hàng và trạng thái thanh toán rõ ràng.
- Đơn hoàn tất click-and-collect tại nhà thuốc.
- Đơn giao thất bại nhưng còn khả năng giao lại.
- Đơn bị từ chối nhận hoặc quá hạn nhận, cần hoàn về, hủy hoặc hoàn tiền.
- Tin nhắn sau bán đã được gửi.
- Ticket CSKH được tạo nếu có đánh giá xấu, giao thất bại nhiều lần hoặc khách cần hỗ trợ thêm.

#### Automation point

- Đồng bộ ePOD từ đối tác giao hàng về OMS.
- Tự động đóng đơn khi có đủ điều kiện: giao thành công, POD hợp lệ, COD đã ghi nhận hoặc đơn đã thanh toán trước.
- Tự động gửi hướng dẫn sử dụng, thông tin hỗ trợ và lời mời đánh giá.
- Tự động tạo nhắc việc nếu khách vắng mặt, giao thất bại hoặc click-and-collect gần quá hạn.
- Tự động tạo ticket CSKH khi khách đánh giá thấp hoặc phản hồi có từ khóa tiêu cực.
- Tự động chuyển trạng thái hoàn về nếu quá số lần giao hoặc quá thời gian giữ đơn.

#### Text annotation gợi ý cho BPMN

- "Hoàn tất giao nhận chỉ được ghi nhận khi có OTP/POD hợp lệ hoặc xác nhận tại quầy nhận."
- "Nếu giao lần đầu không thành công, cần liên hệ khách hàng để sắp xếp lại lịch giao trước khi hoàn về."
- "Sau khi đơn hoàn tất, hệ thống kích hoạt thông điệp sau bán: hướng dẫn sử dụng, kênh tư vấn dược sĩ và đánh giá dịch vụ."

### 7.11. Quy trình 9: Xử lý đổi trả, khiếu nại và tư vấn sau bán

#### Mục tiêu

Mục tiêu của quy trình là tiếp nhận và xử lý các phát sinh sau khi khách đã nhận hàng hoặc sau khi giao nhận gặp ngoại lệ. Phát sinh có thể gồm yêu cầu đổi trả, hoàn tiền, khiếu nại chất lượng sản phẩm, sai sản phẩm, thiếu hàng, giao chậm, thái độ phục vụ hoặc nhu cầu được dược sĩ tư vấn thêm về cách dùng thuốc OTC.

Đây là quy trình thể hiện rõ đặc thù của bán lẻ dược phẩm. Với thuốc và sản phẩm chăm sóc sức khỏe, xử lý sau bán không chỉ là dịch vụ khách hàng mà còn liên quan đến an toàn người dùng, điều kiện bảo quản, truy xuất lô hàng, chính sách đổi trả và trách nhiệm tư vấn chuyên môn.

#### Tác nhân/pool-lane

- **Khách hàng**: gửi yêu cầu đổi trả, khiếu nại, hình ảnh sản phẩm, hóa đơn hoặc yêu cầu tư vấn sau bán.
- **CSKH**: tiếp nhận ticket, xác minh thông tin, phân loại sự cố, theo dõi SLA và phản hồi khách.
- **Dược sĩ**: tư vấn cách dùng, kiểm tra phản ánh liên quan đến thuốc và đánh giá rủi ro sử dụng.
- **Nhà thuốc/kho xử lý**: kiểm tra đơn gốc, đối chiếu sản phẩm và tiếp nhận hàng đổi trả nếu đủ điều kiện.
- **Đối tác giao hàng**: cung cấp thông tin vận chuyển, POD, thời gian giao, lý do giao thất bại hoặc tình trạng hư hỏng.
- **OMS/CRM**: lưu ticket, lịch sử đơn hàng, trạng thái xử lý, quyết định hoàn tiền/đổi hàng và kết quả đóng ticket.

Trong BPMN, **Khách hàng** và **Đối tác giao hàng** là pool ngoài; **CSKH**, **Dược sĩ**, **Nhà thuốc/kho xử lý** và **OMS/CRM** là lane trong pool FPT Long Châu.

#### Dữ liệu đầu vào/data objects

- Ticket khiếu nại hoặc yêu cầu sau bán.
- Đơn hàng gốc và hóa đơn.
- Lịch sử giao hàng/POD.
- Ảnh sản phẩm, bao bì, tem nhãn, lô hàng và hạn dùng.
- Chính sách đổi trả áp dụng tại thời điểm xử lý.
- Transcript chat/call với khách hàng.
- Phiếu tư vấn dược sĩ nếu có vấn đề liên quan đến cách dùng.
- Biên bản xử lý, phiếu đổi hàng hoặc yêu cầu hoàn tiền.
- Mức độ ưu tiên và SLA ticket.

#### Luồng xử lý

Quy trình bắt đầu khi khách chủ động liên hệ qua tổng đài, chat, app, website hoặc nhà thuốc, hoặc khi hệ thống tự tạo ticket từ tín hiệu bất thường như giao thất bại, khách đánh giá thấp, phản hồi tiêu cực hoặc đơn bị hoàn về. CSKH tiếp nhận yêu cầu, tra cứu đơn gốc và xác minh mã đơn, sản phẩm, ngày nhận hàng, trạng thái thanh toán và nội dung phản ánh.

Sau khi xác minh, CSKH phân loại ticket thành các nhóm chính: đổi trả/hoàn tiền, khiếu nại giao vận, sai hoặc thiếu sản phẩm, phản ánh chất lượng sản phẩm, hoặc tư vấn sau bán. Với yêu cầu tư vấn sử dụng thuốc OTC, CSKH chuyển ticket sang dược sĩ. Dược sĩ xem thông tin sản phẩm, nội dung khách mô tả và lịch sử tư vấn nếu có, sau đó đưa ra hướng dẫn phù hợp trong phạm vi tư vấn dược. Nếu khách mô tả dấu hiệu bất thường hoặc có yếu tố rủi ro, dược sĩ khuyến nghị khách đến cơ sở y tế.

Với yêu cầu đổi trả hoặc hoàn tiền, CSKH kiểm tra điều kiện theo chính sách: thời hạn yêu cầu, tình trạng bao bì, hóa đơn, nhóm sản phẩm được phép đổi trả và lý do đổi trả. Nếu đủ điều kiện, hệ thống tạo phiếu đổi trả. Nhà thuốc hoặc kho tiếp nhận sản phẩm hoàn về, kiểm tra tình trạng thực tế và đối chiếu với ảnh/ghi chú của khách. Sau đó quy trình chuyển sang đổi sản phẩm mới, hoàn tiền, cấp voucher/chính sách hỗ trợ hoặc từ chối đổi trả với lý do rõ ràng.

Với khiếu nại giao vận, CSKH đối chiếu POD, tracking, thời điểm giao, người nhận và thông tin từ đối tác giao hàng. Nếu lỗi thuộc giao vận như giao chậm, hư hỏng trong vận chuyển hoặc giao sai địa chỉ, ticket được chuyển cho đối tác giao hàng để xác minh. Tùy kết quả, Long Châu có thể hỗ trợ giao lại, đổi hàng, hoàn tiền hoặc phản hồi khách theo chính sách dịch vụ.

Với phản ánh chất lượng sản phẩm, CSKH thu thập ảnh sản phẩm, tem nhãn, số lô, hạn dùng và điều kiện bảo quản sau khi khách nhận hàng. Dược sĩ hoặc bộ phận phụ trách chất lượng đánh giá mức độ nghiêm trọng. Nếu chỉ là thắc mắc cách dùng, ticket có thể xử lý bằng tư vấn. Nếu có dấu hiệu lỗi sản phẩm, sai lô, hư hỏng hoặc nghi ngờ ảnh hưởng an toàn, ticket cần chuyển cấp cho quản lý/chất lượng.

Sau khi có kết quả xử lý, CSKH phản hồi khách qua kênh phù hợp, cập nhật biên bản xử lý và đóng ticket khi khách đã được thông báo. Nếu khách không đồng ý với kết quả, ticket có thể được mở lại hoặc chuyển cấp cao hơn. Dữ liệu ticket được dùng để phân tích nguyên nhân lặp lại theo SKU, nhà thuốc, khu vực hoặc đối tác giao hàng.

#### Gateway/điểm quyết định

- **Yêu cầu thuộc loại nào?** Phân nhánh đổi trả/hoàn tiền, giao vận, sản phẩm, tư vấn sau bán hoặc vấn đề khác.
- **Có tra cứu được đơn hàng gốc không?** Nếu không, CSKH cần xác minh thủ công.
- **Yêu cầu đổi trả có đủ điều kiện không?** Dựa trên hóa đơn, thời hạn, tình trạng sản phẩm, nhóm sản phẩm và lý do đổi trả.
- **Vấn đề có liên quan đến chuyên môn dược không?** Nếu có, chuyển dược sĩ tư vấn hoặc đánh giá rủi ro.
- **Có dấu hiệu ảnh hưởng an toàn/chất lượng sản phẩm không?** Nếu có, chuyển cấp cho quản lý hoặc bộ phận chất lượng.
- **Lỗi thuộc nhà thuốc, giao vận, khách hàng hay sản phẩm?** Gateway này quyết định bên chịu trách nhiệm và phương án xử lý.
- **Khách đồng ý với kết quả xử lý không?** Nếu đồng ý, đóng ticket. Nếu không, mở lại hoặc chuyển cấp cao hơn.

#### Đầu ra

- Ticket đóng với kết quả đổi hàng.
- Ticket đóng với kết quả hoàn tiền hoặc hoàn một phần.
- Ticket đóng với kết quả tư vấn sau bán hoàn tất.
- Ticket bị từ chối đổi trả nhưng có lý do và bằng chứng rõ ràng.
- Ticket chuyển cấp đến quản lý, bộ phận chất lượng hoặc đối tác giao hàng.
- Dữ liệu phản hồi được lưu vào CRM để phân tích chất lượng dịch vụ, chất lượng giao hàng và vấn đề sản phẩm.

#### Automation point

- Tự động tạo ticket khi đơn giao thất bại nhiều lần, đơn bị hoàn về, khách đánh giá thấp hoặc có phản hồi tiêu cực.
- Tự động định tuyến ticket theo loại sự cố: giao vận, đổi trả, tư vấn dược, chất lượng sản phẩm hoặc thanh toán/hoàn tiền.
- Tự động kiểm tra điều kiện cơ bản của yêu cầu đổi trả dựa trên ngày mua, nhóm sản phẩm, hóa đơn và trạng thái đơn.
- Tự động gắn SLA timer theo mức độ ưu tiên.
- Tự động nhắc CSKH hoặc dược sĩ khi ticket gần quá hạn.
- Tự động tổng hợp lý do khiếu nại theo SKU, nhà thuốc, đối tác giao hàng và khu vực.

#### Text annotation gợi ý cho BPMN

- "Chính sách đổi trả có thể có giới hạn theo thời gian, tình trạng sản phẩm và nhóm hàng; cần kiểm tra chính sách tại thời điểm xử lý."
- "Tư vấn sau bán không thay thế chẩn đoán y khoa; trường hợp có dấu hiệu rủi ro cần khuyến nghị khách đến cơ sở y tế."
- "Ticket chất lượng sản phẩm cần lưu ảnh, hóa đơn, số lô và hạn dùng để phục vụ truy xuất."
- "Khi khách không đồng ý với kết quả xử lý, ticket không nên đóng ngay mà cần nhánh chuyển cấp."

### 7.12. Liên kết end-to-end giữa 9 quy trình

Chín quy trình trên tạo thành một chuỗi xử lý thống nhất. Quy trình 1 chuyển nhu cầu rời rạc từ app, website hoặc hotline thành yêu cầu có mã phiên. Quy trình 2 kiểm soát điều kiện bán bằng cách phân loại OTC/Rx và nhận diện trường hợp cần dược sĩ. Quy trình 3 bổ sung lớp tư vấn chuyên môn để bảo đảm sản phẩm cuối cùng phù hợp với nhu cầu khách hàng.

Sau khi sản phẩm được xác nhận, quy trình 4 chọn điểm xử lý O2O dựa trên tồn kho, khoảng cách và SLA. Quy trình 5 chốt thanh toán và tạo sales order. Quy trình 6 chuyển đơn hàng trên hệ thống thành kiện hàng vật lý đã được kiểm tra. Quy trình 7 bàn giao kiện hàng cho giao vận hoặc chuẩn bị khu vực chờ nhận tại nhà thuốc. Quy trình 8 xác nhận kết quả giao/nhận và kích hoạt thông điệp sau bán. Quy trình 9 xử lý các phát sinh như đổi trả, khiếu nại, hoàn tiền, giao thất bại hoặc tư vấn sau bán.

Khi triển khai trên WFMS/BPMS để demo, nhóm có thể dùng các trạng thái chính làm cột công việc: `Mới tiếp nhận`, `Chờ phân loại`, `Chờ tư vấn`, `Chờ tồn kho`, `Chờ thanh toán`, `Đang soạn hàng`, `Chờ bàn giao`, `Đang giao/Sẵn sàng nhận`, `Hoàn tất`, `Ticket sau bán`. Một số điểm tự động hóa có thể mô phỏng bằng rule, checklist hoặc trigger, ví dụ tự động gắn cờ đơn cần dược sĩ, tự động chuyển trạng thái sau thanh toán, tự động tạo ticket khi khách đánh giá thấp hoặc giao thất bại nhiều lần.
