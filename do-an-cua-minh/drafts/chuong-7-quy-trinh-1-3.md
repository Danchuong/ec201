# Bản nháp Chương 7: Quy trình nghiệp vụ bán thuốc OTC đa kênh tại FPT Long Châu

Đề tài: **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

Ghi chú phạm vi: Nội dung dưới đây là bản mô tả quy trình ở mức học thuật, được xây dựng từ khung quy trình đã xác định ở Chương 6 và file đặc tả quy trình. Do nhóm không có quyền truy cập hệ thống nội bộ của FPT Long Châu, các bước về OMS, CRM, rule engine, OCR hoặc tự động hóa được trình bày như mô hình suy luận hợp lý để phục vụ phân tích BPMN/WFMS, không khẳng định là quy trình vận hành chính thức của doanh nghiệp.

## 7.1. Quy trình 1: Tiếp nhận nhu cầu mua thuốc OTC đa kênh

### 7.1.1. Mục tiêu

Mục tiêu của quy trình là ghi nhận nhu cầu mua thuốc OTC từ nhiều điểm chạm khác nhau như ứng dụng, website hoặc hotline, sau đó chuẩn hóa thông tin thành một yêu cầu xử lý có mã phiên rõ ràng. Đây là điểm bắt đầu của luồng bán thuốc OTC theo mô hình O2O, vì thông tin được tiếp nhận ở kênh online hoặc tổng đài nhưng việc tư vấn, kiểm tra tồn kho, soạn hàng và giao nhận có thể được xử lý bởi nhà thuốc hoặc điểm vận hành phù hợp.

Quy trình này cần bảo đảm ba yêu cầu chính. Thứ nhất, nhu cầu của khách hàng phải được ghi nhận đầy đủ, bao gồm sản phẩm cần mua, số lượng, thông tin liên hệ và địa chỉ giao hàng hoặc lựa chọn nhận tại nhà thuốc. Thứ hai, hệ thống cần nhận diện sớm các dấu hiệu có thể khiến đơn hàng không còn là đơn OTC thuần túy, chẳng hạn khách tải toa thuốc, chọn sản phẩm có khả năng thuộc nhóm Rx hoặc mô tả triệu chứng cần dược sĩ tư vấn. Thứ ba, yêu cầu sau khi tiếp nhận phải có trạng thái và mã tham chiếu để các quy trình tiếp theo có thể xử lý, truy vết và cập nhật cho khách hàng.

### 7.1.2. Tác nhân/pool-lane

Trong BPMN, quy trình có thể được mô hình hóa bằng hai pool chính: **Khách hàng** và **FPT Long Châu**. Pool FPT Long Châu nên được chia thành các lane để thể hiện trách nhiệm nghiệp vụ khác nhau.

- **Khách hàng**: Người phát sinh nhu cầu mua thuốc OTC, nhập thông tin trên app/web hoặc liên hệ hotline để được hỗ trợ đặt hàng.
- **Kênh số/Call center**: Gồm ứng dụng, website và nhân viên tổng đài. Lane này tiếp nhận yêu cầu ban đầu, hỗ trợ khách hàng nhập thông tin, kiểm tra các trường bắt buộc và truyền dữ liệu sang hệ thống xử lý đơn.
- **OMS Long Châu**: Hệ thống quản lý yêu cầu/đơn hàng, chịu trách nhiệm tạo mã phiên xử lý, lưu trạng thái ban đầu và chuyển tiếp yêu cầu sang bước kiểm tra OTC/Rx.

### 7.1.3. Dữ liệu đầu vào/data objects

Các data object nên được thể hiện trong BPMN vì chúng là căn cứ để quy trình chuyển sang bước kiểm tra đơn, tư vấn hoặc xử lý ngoại lệ.

- **Hồ sơ khách hàng**: Thông tin định danh cơ bản, số điện thoại, lịch sử mua hàng và thông tin thành viên nếu khách đã đăng nhập hoặc cung cấp số điện thoại.
- **Giỏ thuốc OTC**: Danh sách sản phẩm khách chọn, số lượng, đơn vị bán và giá tham khảo tại thời điểm đặt.
- **Địa chỉ giao hàng hoặc lựa chọn nhận tại nhà thuốc**: Dữ liệu phục vụ bước định tuyến O2O ở các quy trình sau.
- **Lịch sử mua**: Dữ liệu tham khảo để hỗ trợ gợi ý sản phẩm thường mua, kiểm tra tần suất mua bất thường hoặc hỗ trợ dược sĩ khi tư vấn.
- **Consent liên hệ**: Sự đồng ý của khách hàng đối với việc Long Châu liên hệ qua điện thoại, chat, SMS hoặc thông báo ứng dụng để xác nhận nhu cầu và tư vấn.
- **Nội dung khách ghi chú**: Triệu chứng, nhu cầu sử dụng, tên thuốc khách muốn mua hoặc yêu cầu tư vấn thêm.

### 7.1.4. Luồng xử lý mô tả bằng văn

Quy trình bắt đầu khi khách hàng phát sinh nhu cầu mua thuốc OTC. Nếu khách sử dụng app hoặc website, khách tìm kiếm sản phẩm, thêm sản phẩm vào giỏ và nhập thông tin giao nhận. Nếu khách gọi hotline, nhân viên tổng đài thay mặt khách ghi nhận nhu cầu, nhập tên sản phẩm, số lượng, thông tin liên hệ và địa chỉ giao hàng vào hệ thống.

Sau khi dữ liệu ban đầu được nhập, kênh tiếp nhận kiểm tra các trường bắt buộc. Những thông tin tối thiểu cần có gồm số điện thoại, tên khách hàng hoặc tên người nhận, sản phẩm cần mua, số lượng, địa chỉ giao hàng hoặc lựa chọn nhận tại nhà thuốc. Với khách hàng đã có hồ sơ thành viên, hệ thống có thể tự động điền một phần thông tin như số điện thoại, địa chỉ thường dùng hoặc lịch sử sản phẩm đã mua. Tuy nhiên, khách hàng vẫn cần xác nhận lại vì thuốc là nhóm hàng có ảnh hưởng trực tiếp đến sức khỏe.

Khi thông tin còn thiếu hoặc có định dạng không hợp lệ, kênh số hoặc tổng đài yêu cầu khách bổ sung. Ví dụ, số điện thoại sai định dạng, địa chỉ giao hàng thiếu phường/xã, khách chưa chọn số lượng, hoặc sản phẩm trong giỏ chưa đủ thông tin biến thể. Nếu khách không bổ sung được, yêu cầu được giữ ở trạng thái nháp hoặc dừng tiếp nhận.

Nếu thông tin đã đủ, OMS tạo mã phiên xử lý và ghi nhận trạng thái ban đầu là `Mới tiếp nhận`. Ở thời điểm này, hệ thống chưa nên xem đây là đơn hàng đã xác nhận, mà chỉ là yêu cầu mua thuốc hợp lệ để chuyển sang bước kiểm tra điều kiện bán. Việc tách "yêu cầu mua thuốc" khỏi "đơn hàng đã xác nhận" giúp quy trình kiểm soát tốt hơn các trường hợp cần dược sĩ tư vấn, cần kiểm tra toa hoặc không đủ điều kiện bán online.

Sau khi mã phiên được tạo, OMS chuyển dữ liệu sang quy trình kiểm tra toa thuốc và phân loại đơn OTC/Rx. Nếu trong yêu cầu có ảnh toa thuốc, sản phẩm nghi ngờ thuộc nhóm kê đơn hoặc ghi chú của khách cho thấy tình trạng sức khỏe cần đánh giá thêm, yêu cầu được đánh dấu để ưu tiên kiểm tra chuyên môn ở bước tiếp theo.

### 7.1.5. Gateway/điểm quyết định

Các gateway chính nên được thể hiện bằng exclusive gateway trong BPMN.

- **Khách tự đặt hay cần hotline hỗ trợ?** Nếu khách tự đặt qua app/web, hệ thống thu thập dữ liệu trực tiếp. Nếu khách cần hỗ trợ, tổng đài viên nhập thay và xác nhận lại thông tin với khách.
- **Thông tin đặt hàng đã đủ chưa?** Nếu chưa đủ, quy trình quay lại bước yêu cầu bổ sung. Nếu đã đủ, OMS tạo mã phiên xử lý.
- **Có dấu hiệu cần kiểm tra Rx hoặc tư vấn chuyên môn không?** Nếu có ảnh toa, sản phẩm có khả năng là thuốc kê đơn hoặc ghi chú triệu chứng nhạy cảm, yêu cầu được gắn cờ để bước sau kiểm tra kỹ hơn. Nếu không có dấu hiệu đặc biệt, yêu cầu vẫn chuyển sang phân loại OTC/Rx theo rule thông thường.
- **Khách đã đồng ý để Long Châu liên hệ chưa?** Nếu có consent, quy trình có thể dùng điện thoại/chat/SMS để xác nhận hoặc tư vấn. Nếu chưa có, hệ thống cần yêu cầu khách xác nhận quyền liên hệ trước khi chuyển sang các bước có tương tác chủ động.

### 7.1.6. Đầu ra

Đầu ra của quy trình là một **yêu cầu mua thuốc hợp lệ** kèm mã phiên xử lý. Yêu cầu này có trạng thái ban đầu `Mới tiếp nhận`, chứa dữ liệu khách hàng, giỏ thuốc OTC, thông tin giao nhận và các cờ nghiệp vụ nếu có. Đầu ra này là đầu vào trực tiếp cho quy trình kiểm tra toa thuốc và phân loại đơn OTC/Rx.

Trong trường hợp thông tin không đầy đủ và khách không bổ sung, đầu ra có thể là yêu cầu chưa hoàn tất hoặc yêu cầu bị dừng tiếp nhận. Trạng thái này cần được lưu để tránh mất thông tin và để CSKH có thể hỗ trợ lại nếu khách liên hệ sau.

### 7.1.7. Automation point

Các điểm tự động hóa nên được đưa vào BPMN dưới dạng service task hoặc business rule task.

- **Tự động điền thông tin thành viên** dựa trên số điện thoại, tài khoản đăng nhập hoặc lịch sử mua gần nhất.
- **Validate địa chỉ và số điện thoại** để giảm lỗi giao hàng ở các bước sau.
- **Tạo mã yêu cầu/mã phiên xử lý** ngay khi thông tin tối thiểu đã hợp lệ.
- **Đẩy ticket vào trạng thái `Mới tiếp nhận`** trên OMS/WFMS để các bộ phận tiếp theo có thể nhận việc.
- **Gắn cờ dấu hiệu cần kiểm tra chuyên môn** nếu có ảnh toa, từ khóa liên quan đến thuốc kê đơn hoặc nội dung khách ghi chú có rủi ro.
- **Gửi thông báo xác nhận tiếp nhận** qua app, SMS hoặc kênh chat nếu khách đã đồng ý nhận liên hệ.

### 7.1.8. Text annotation gợi ý cho BPMN

- "Thuốc kê đơn không xử lý như đơn OTC thông thường; nếu yêu cầu có dấu hiệu Rx, chuyển sang bước kiểm tra toa/duyệt dược sĩ."
- "Mã phiên xử lý chỉ xác nhận đã tiếp nhận nhu cầu, chưa đồng nghĩa đơn hàng đã được bán hoặc giao."
- "Thông tin liên hệ và địa chỉ giao hàng cần được xác thực sớm để giảm lỗi ở bước định tuyến O2O."

## 7.2. Quy trình 2: Kiểm tra toa thuốc và phân loại đơn OTC/Rx

### 7.2.1. Mục tiêu

Mục tiêu của quy trình là xác định yêu cầu mua thuốc vừa tiếp nhận thuộc nhóm OTC thuần, có thành phần Rx, hoặc cần dược sĩ kiểm tra thêm trước khi tiếp tục. Đây là điểm quyết định nghiệp vụ quan trọng trong quy trình bán thuốc đa kênh của Long Châu, vì ngành dược có yêu cầu tuân thủ cao hơn bán lẻ thông thường. Một đơn hàng không nên được chuyển thẳng sang tồn kho, thanh toán hoặc giao hàng nếu chưa chắc sản phẩm phù hợp với điều kiện bán.

Quy trình này giúp giảm rủi ro bán sai loại thuốc, xử lý sai đơn có toa, hoặc bỏ qua các tín hiệu cho thấy khách hàng cần tư vấn chuyên môn. Kết quả phân loại cũng tạo dữ liệu đầu vào cho quy trình tư vấn dược sĩ, đồng thời hỗ trợ lưu vết lý do xử lý để phục vụ CSKH, tuân thủ và đánh giá chất lượng sau này.

### 7.2.2. Tác nhân/pool-lane

Quy trình có thể được mô hình hóa với các pool/lane sau.

- **OMS**: Nhận yêu cầu từ quy trình tiếp nhận, đối chiếu danh mục SKU, áp dụng rule phân loại và tạo trạng thái xử lý.
- **Dược sĩ kiểm duyệt**: Kiểm tra thủ công các trường hợp hệ thống không đủ chắc chắn, có ảnh toa thuốc, có sản phẩm Rx hoặc có dấu hiệu cần tư vấn.
- **Khách hàng**: Bổ sung ảnh toa, xác nhận thông tin, đổi sản phẩm hoặc nhận thông báo từ chối/dừng xử lý nếu đơn không đủ điều kiện.

Trong BPMN, OMS và dược sĩ kiểm duyệt có thể đặt trong pool FPT Long Châu với hai lane riêng. Khách hàng nên là pool riêng vì khách không thuộc phạm vi kiểm soát nội bộ của doanh nghiệp.

### 7.2.3. Dữ liệu đầu vào/data objects

- **Yêu cầu mua thuốc đã tiếp nhận**: Bao gồm mã phiên xử lý, thông tin khách hàng, giỏ hàng và ghi chú từ quy trình 1.
- **Ảnh toa thuốc**: File ảnh hoặc tài liệu do khách tải lên, có thể được dùng để OCR và kiểm tra thủ công.
- **Danh mục SKU**: Danh mục sản phẩm, mã hàng, nhóm hàng, trạng thái OTC/Rx, điều kiện bán và các thông tin cảnh báo liên quan.
- **Rule phân loại thuốc**: Tập luật nghiệp vụ dùng để xác định sản phẩm OTC, Rx, sản phẩm cần tư vấn hoặc sản phẩm không bán online.
- **Checklist tuân thủ**: Danh sách điều kiện cần kiểm tra như toa có rõ không, thông tin bệnh nhân có đầy đủ không, sản phẩm có thuộc nhóm cần dược sĩ xác nhận không.
- **Log phân loại**: Dữ liệu ghi lại rule đã áp dụng, người duyệt nếu có và lý do chuyển trạng thái.

### 7.2.4. Luồng xử lý mô tả bằng văn

Quy trình bắt đầu khi OMS nhận yêu cầu mua thuốc từ quy trình tiếp nhận. Hệ thống đọc danh sách sản phẩm trong giỏ và đối chiếu với danh mục SKU hiện có. Với mỗi sản phẩm, OMS kiểm tra nhóm phân loại, điều kiện bán, trạng thái còn kinh doanh và các cảnh báo nghiệp vụ nếu có. Nếu khách có tải ảnh toa thuốc, ảnh này được gắn vào mã phiên xử lý để phục vụ bước kiểm tra.

Trong trường hợp có ảnh toa, hệ thống có thể thực hiện OCR để trích xuất thông tin cơ bản như tên thuốc, hàm lượng, số lượng hoặc hướng dẫn sử dụng nếu ảnh đủ rõ. Kết quả OCR không nên được dùng như quyết định cuối cùng, mà chỉ là dữ liệu hỗ trợ cho rule engine và dược sĩ. Nếu ảnh toa bị mờ, thiếu trang, thiếu thông tin nhận diện hoặc không đọc được tên thuốc, quy trình chuyển sang trạng thái yêu cầu khách bổ sung.

Tiếp theo, rule engine phân loại đơn theo ba nhóm chính. Nhóm thứ nhất là **OTC thuần**, tức toàn bộ sản phẩm trong yêu cầu thuộc nhóm không kê đơn và không có tín hiệu rủi ro cần xử lý riêng. Nhóm thứ hai là **cần dược sĩ**, gồm các trường hợp có ảnh toa, có sản phẩm Rx, có sản phẩm hệ thống không phân loại chắc chắn, hoặc có ghi chú triệu chứng cần đánh giá. Nhóm thứ ba là **yêu cầu bổ sung/từ chối**, áp dụng khi thông tin không đủ, ảnh toa không hợp lệ, sản phẩm không được bán theo kênh online hoặc khách không thể cung cấp thông tin cần thiết.

Với đơn OTC thuần, OMS cập nhật trạng thái để chuyển sang quy trình tư vấn dược sĩ hoặc bước xác nhận sản phẩm phù hợp tùy thiết kế của nhóm. Trong bối cảnh đề tài này, dù đơn là OTC, vẫn nên có một mức tư vấn hoặc xác nhận thông tin cơ bản để phù hợp đặc thù bán thuốc. Với đơn cần dược sĩ, hệ thống tạo task cho dược sĩ kiểm duyệt. Dược sĩ xem danh sách sản phẩm, ảnh toa nếu có, nội dung khách ghi chú và lịch sử mua liên quan. Sau khi kiểm tra, dược sĩ có thể xác nhận đơn tiếp tục, yêu cầu khách bổ sung, đề xuất đổi sản phẩm hoặc dừng bán và khuyến nghị khách đến cơ sở y tế.

Trong trường hợp phải yêu cầu bổ sung, khách hàng nhận thông báo qua kênh đã đồng ý liên hệ. Khách có thể tải lại ảnh toa, sửa thông tin, bỏ sản phẩm không phù hợp hoặc xác nhận muốn được tư vấn. Nếu khách bổ sung đúng hạn, quy trình quay lại bước kiểm tra. Nếu khách không phản hồi hoặc thông tin vẫn không đạt, OMS cập nhật trạng thái dừng xử lý hoặc từ chối theo lý do cụ thể.

### 7.2.5. Gateway/điểm quyết định

- **Có toa thuốc hay không?** Nếu có ảnh toa, quy trình kích hoạt OCR và/hoặc dược sĩ kiểm tra. Nếu không có toa, hệ thống tiếp tục đối chiếu danh mục SKU.
- **Ảnh toa có rõ và đủ thông tin không?** Nếu ảnh rõ, dữ liệu được dùng để hỗ trợ kiểm tra. Nếu ảnh mờ hoặc thiếu, khách hàng được yêu cầu bổ sung.
- **Đơn là OTC hoàn toàn hay có Rx?** Nếu toàn bộ sản phẩm là OTC và không có cảnh báo khác, đơn được phân loại `OTC thuần`. Nếu có Rx hoặc sản phẩm chưa chắc phân loại, đơn chuyển sang `Cần dược sĩ`.
- **Có cần dược sĩ xem thủ công không?** Nếu rule engine không đủ chắc chắn, nếu sản phẩm có cảnh báo hoặc nếu nội dung khách khai báo có rủi ro, hệ thống tạo task cho dược sĩ.
- **Khách có bổ sung thông tin đúng yêu cầu không?** Nếu có, quy trình kiểm tra lại. Nếu không, yêu cầu được dừng hoặc từ chối với lý do rõ ràng.
- **Dược sĩ cho phép tiếp tục hay khuyến nghị dừng bán?** Nếu được phép tiếp tục, yêu cầu chuyển sang tư vấn/xác nhận sản phẩm. Nếu không, OMS lưu lý do và thông báo hướng xử lý phù hợp cho khách hàng.

### 7.2.6. Đầu ra

Đầu ra của quy trình là trạng thái phân loại có thể dùng cho các bước tiếp theo.

- **`OTC thuần`**: Đơn chỉ gồm sản phẩm OTC, thông tin đủ, có thể chuyển sang bước tư vấn/xác nhận sản phẩm và xử lý O2O.
- **`Cần dược sĩ`**: Đơn có Rx, ảnh toa, sản phẩm cần kiểm tra hoặc dấu hiệu rủi ro cần chuyên môn dược xác nhận.
- **`Yêu cầu bổ sung/Từ chối`**: Đơn chưa đủ dữ liệu, toa không hợp lệ, khách không bổ sung thông tin hoặc sản phẩm không đủ điều kiện xử lý trong luồng OTC online.

Ngoài trạng thái chính, quy trình cần tạo **log lý do phân loại**. Log này giúp chứng minh vì sao đơn được chuyển tiếp, vì sao cần dược sĩ hoặc vì sao bị từ chối. Đây là dữ liệu quan trọng trong môi trường bán lẻ dược phẩm vì quyết định xử lý đơn liên quan trực tiếp đến tuân thủ và an toàn người dùng.

### 7.2.7. Automation point

- **OCR ảnh toa** để trích xuất thông tin cơ bản từ ảnh khách tải lên, hỗ trợ dược sĩ đọc nhanh hơn.
- **Rule engine phân loại OTC/Rx** dựa trên danh mục SKU, nhóm thuốc và điều kiện bán.
- **Tự động flag đơn cần dược sĩ xem thủ công** khi có sản phẩm Rx, ảnh toa, thông tin mơ hồ hoặc dấu hiệu rủi ro.
- **Tự động gửi yêu cầu bổ sung** nếu ảnh toa mờ, thiếu dữ liệu hoặc thông tin khách nhập chưa đủ.
- **Ghi log lý do phân loại** để phục vụ truy vết, CSKH và kiểm tra tuân thủ.
- **Tạo task kiểm duyệt** cho dược sĩ, kèm dữ liệu đầu vào cần xem xét như ảnh toa, giỏ hàng, lịch sử mua và ghi chú khách hàng.

### 7.2.8. Text annotation gợi ý cho BPMN

- "Quy trình cần lưu vết lý do phân loại để phục vụ tuân thủ, CSKH và kiểm tra chất lượng."
- "OCR chỉ hỗ trợ đọc toa, không thay thế quyết định chuyên môn của dược sĩ."
- "Đơn có thành phần Rx hoặc thông tin chưa rõ phải được tách khỏi luồng OTC thuần trước khi xác nhận bán."

## 7.3. Quy trình 3: Tư vấn dược sĩ và xác nhận sản phẩm phù hợp

### 7.3.1. Mục tiêu

Mục tiêu của quy trình là bảo đảm khách hàng được tư vấn đúng sản phẩm, đúng nhu cầu và hiểu các hướng dẫn sử dụng cơ bản trước khi đơn chuyển sang các bước tồn kho, thanh toán và giao nhận. Trong bối cảnh FPT Long Châu, tư vấn dược sĩ là điểm khác biệt quan trọng giữa bán thuốc và bán lẻ thông thường. Ngay cả với thuốc OTC, khách hàng vẫn có thể chọn sai sản phẩm, nhầm hàm lượng, dùng trùng hoạt chất hoặc bỏ qua dấu hiệu cần đi khám.

Quy trình này không nhằm thay thế chẩn đoán y khoa. Vai trò của dược sĩ trong mô hình BPMN là kiểm tra thông tin khách khai báo ở mức cần thiết, tư vấn cách dùng cơ bản, cảnh báo lưu ý phổ biến, đề xuất sản phẩm thay thế khi sản phẩm gốc không phù hợp hoặc hướng dẫn khách đến cơ sở y tế khi có dấu hiệu rủi ro.

### 7.3.2. Tác nhân/pool-lane

- **Khách hàng**: Cung cấp thêm thông tin về nhu cầu, triệu chứng, đối tượng sử dụng, độ tuổi, tình trạng dị ứng hoặc thuốc đang dùng nếu được hỏi; xác nhận chấp nhận sản phẩm cuối cùng.
- **Dược sĩ tư vấn**: Xem kết quả phân loại, hỏi thêm thông tin cần thiết, tư vấn sản phẩm, hướng dẫn cách dùng và quyết định có tiếp tục bán hay không.
- **CRM/Chat/Call**: Kênh giao tiếp và lưu vết tư vấn, gồm chat trong app/web, cuộc gọi hotline hoặc ghi chú CRM.
- **OMS**: Cập nhật danh mục sản phẩm đã được khách xác nhận và chuyển trạng thái cho bước xử lý tiếp theo.

Trong BPMN, khách hàng nên nằm ở pool riêng. FPT Long Châu có thể gồm các lane dược sĩ tư vấn, CRM/Chat/Call và OMS để thể hiện rõ sự phối hợp giữa con người và hệ thống.

### 7.3.3. Dữ liệu đầu vào/data objects

- **Kết quả phân loại OTC/Rx**: Trạng thái từ quy trình 2, cho biết đơn OTC thuần, cần dược sĩ hoặc cần bổ sung thông tin.
- **Phiếu tư vấn**: Biểu mẫu ghi nhận nội dung tư vấn, câu hỏi đã hỏi, khuyến nghị và kết luận của dược sĩ.
- **Triệu chứng khách khai báo**: Thông tin khách tự mô tả hoặc trả lời khi dược sĩ hỏi thêm.
- **Danh sách sản phẩm thay thế**: Các sản phẩm cùng công dụng hoặc phù hợp hơn nếu sản phẩm gốc hết hàng, không phù hợp hoặc khách cần lựa chọn khác.
- **Cảnh báo chống chỉ định cơ bản**: Các lưu ý ở mức thông tin phổ biến như đối tượng trẻ em, phụ nữ có thai, người đang dùng thuốc khác, người có tiền sử dị ứng hoặc bệnh nền.
- **Transcript tư vấn**: Bản ghi chat, tóm tắt cuộc gọi hoặc ghi chú CRM dùng để lưu vết tương tác.
- **Danh mục sản phẩm khách xác nhận**: Danh sách sản phẩm cuối cùng được khách đồng ý sau tư vấn.

### 7.3.4. Luồng xử lý mô tả bằng văn

Quy trình bắt đầu khi yêu cầu mua thuốc đã có kết quả phân loại từ bước kiểm tra OTC/Rx. Nếu đơn là OTC thuần và thông tin rõ ràng, hệ thống có thể tạo phiếu tư vấn ngắn với các nội dung xác nhận cơ bản. Nếu đơn được gắn trạng thái cần dược sĩ, CRM/OMS tạo task cho dược sĩ tư vấn và đính kèm toàn bộ dữ liệu liên quan như giỏ thuốc, ảnh toa nếu có, ghi chú khách hàng và kết quả rule engine.

Dược sĩ xem thông tin ban đầu và xác định có cần hỏi thêm khách hàng hay không. Với các sản phẩm OTC thông dụng, dược sĩ có thể xác nhận nhanh mục đích sử dụng, đối tượng sử dụng và hướng dẫn đọc kỹ thông tin trên bao bì. Với các trường hợp phức tạp hơn, dược sĩ liên hệ khách qua chat hoặc call để hỏi thêm triệu chứng, độ tuổi người dùng, thời gian xuất hiện triệu chứng, thuốc đang dùng, tiền sử dị ứng hoặc tình trạng đặc biệt như mang thai, cho con bú hoặc bệnh nền.

Sau khi có đủ thông tin, dược sĩ đánh giá mức phù hợp của sản phẩm khách chọn. Nếu sản phẩm phù hợp, dược sĩ xác nhận sản phẩm gốc, hướng dẫn cách dùng ở mức cơ bản theo thông tin sản phẩm và nhắc khách đọc kỹ hướng dẫn sử dụng. Nếu sản phẩm gốc chưa phù hợp, dược sĩ đề xuất sản phẩm thay thế hoặc điều chỉnh số lượng/hàm lượng theo hướng phù hợp hơn với nhu cầu đã khai báo. Khách hàng cần xác nhận có chấp nhận sản phẩm thay thế hay không trước khi hệ thống cập nhật giỏ hàng.

Trong một số trường hợp, dược sĩ có thể nhận thấy dấu hiệu khách không nên tự mua thuốc OTC, ví dụ triệu chứng kéo dài, triệu chứng nặng, đối tượng sử dụng có nguy cơ cao hoặc thông tin khách cung cấp không đủ để tư vấn an toàn. Khi đó, quy trình không tiếp tục theo hướng bán hàng thông thường. Dược sĩ ghi nhận kết luận, khuyến nghị khách đến cơ sở y tế hoặc nhà thuốc để được tư vấn trực tiếp, và OMS cập nhật trạng thái dừng bán hoặc chờ khách bổ sung thông tin.

Nếu khách đồng ý với sản phẩm cuối cùng, CRM/Chat/Call lưu transcript tư vấn hoặc ghi chú tóm tắt. OMS cập nhật danh mục sản phẩm đã được xác nhận và chuyển yêu cầu sang bước kiểm tra tồn kho, chọn điểm xử lý đơn hoặc bước tương ứng trong luồng O2O. Nếu khách không đồng ý với sản phẩm gốc hoặc sản phẩm thay thế, yêu cầu có thể bị hủy, tạm dừng hoặc quay lại bước điều chỉnh giỏ thuốc.

### 7.3.5. Gateway/điểm quyết định

- **Có cần dược sĩ hỏi thêm thông tin không?** Nếu thông tin đầy đủ và sản phẩm OTC thông dụng, dược sĩ có thể xác nhận nhanh. Nếu thông tin chưa đủ, quy trình chuyển sang bước liên hệ khách hàng.
- **Khách có phản hồi tư vấn không?** Nếu khách phản hồi, dược sĩ tiếp tục đánh giá. Nếu khách không phản hồi sau thời gian chờ hợp lý, yêu cầu được tạm dừng hoặc chuyển CSKH nhắc lại.
- **Sản phẩm gốc có phù hợp không?** Nếu phù hợp, dược sĩ xác nhận sản phẩm gốc. Nếu không phù hợp, dược sĩ đề xuất sản phẩm thay thế hoặc khuyến nghị dừng bán.
- **Khách chấp nhận sản phẩm gốc hay sản phẩm thay thế?** Nếu khách chấp nhận, OMS cập nhật danh mục sản phẩm cuối cùng. Nếu khách không chấp nhận, yêu cầu có thể hủy hoặc quay lại bước chọn sản phẩm.
- **Có dấu hiệu cần khuyến nghị đi khám không?** Nếu có dấu hiệu rủi ro, dược sĩ không nên tiếp tục xử lý như đơn OTC thông thường, mà cần khuyến nghị khách đến cơ sở y tế hoặc nhà thuốc để được hỗ trợ trực tiếp.
- **Transcript tư vấn đã được lưu chưa?** Nếu đã lưu, quy trình chuyển sang bước tiếp theo. Nếu chưa, CRM cần ghi nhận trước khi đóng task tư vấn để bảo đảm khả năng truy vết.

### 7.3.6. Đầu ra

Đầu ra chính của quy trình là **danh mục sản phẩm đã được khách xác nhận sau tư vấn**. Danh mục này có thể giữ nguyên so với giỏ thuốc ban đầu hoặc đã được điều chỉnh theo tư vấn của dược sĩ. Kèm theo đó là phiếu tư vấn, transcript hoặc ghi chú CRM để lưu lại nội dung tương tác.

Trong trường hợp không tiếp tục bán, đầu ra là **kết quả dừng bán hoặc khuyến nghị hướng xử lý tiếp theo**. Ví dụ, khách được khuyên đến cơ sở y tế, đến nhà thuốc để được tư vấn trực tiếp, bổ sung thông tin hoặc thay đổi nhu cầu mua. Trạng thái này cần được OMS ghi nhận rõ để tránh đơn bị chuyển nhầm sang tồn kho, thanh toán hoặc giao hàng.

### 7.3.7. Automation point

- **Gợi ý kịch bản tư vấn** theo nhóm sản phẩm, trạng thái phân loại và thông tin khách khai báo.
- **Template chat/call** giúp dược sĩ hỏi đủ các thông tin tối thiểu nhưng vẫn giữ giao tiếp nhất quán.
- **Nhắc disclaimer** về giới hạn tư vấn, đặc biệt với trường hợp khách mô tả triệu chứng hoặc hỏi về chẩn đoán.
- **Gợi ý sản phẩm thay thế** dựa trên danh mục sản phẩm, công dụng, tồn kho sơ bộ hoặc nhóm hàng tương đương.
- **Lưu transcript vào CRM** tự động sau khi kết thúc chat/call hoặc sau khi dược sĩ hoàn tất phiếu tư vấn.
- **Cập nhật giỏ hàng cuối cùng** khi khách chấp nhận sản phẩm gốc hoặc sản phẩm thay thế.
- **Tạo cảnh báo dừng bán/chuyển khám** nếu dược sĩ đánh dấu có dấu hiệu rủi ro.

### 7.3.8. Text annotation gợi ý cho BPMN

- "Tư vấn dược sĩ không thay thế chẩn đoán y khoa; trường hợp rủi ro cần khuyến nghị khách đến cơ sở y tế."
- "Sản phẩm thay thế chỉ được cập nhật vào đơn khi khách hàng đã xác nhận."
- "Transcript tư vấn cần được lưu vào CRM để phục vụ truy vết, CSKH và xử lý sau bán."
- "Với thuốc OTC, bước tư vấn vẫn cần nhấn mạnh cách dùng cơ bản, lưu ý an toàn và điều kiện dừng sử dụng khi có dấu hiệu bất thường."

## 7.4. Liên kết giữa ba quy trình đầu

Ba quy trình trên tạo thành đoạn đầu của luồng bán thuốc OTC đa kênh. Quy trình 1 chuyển nhu cầu rời rạc từ app, website hoặc hotline thành một yêu cầu có mã phiên xử lý. Quy trình 2 kiểm soát điều kiện bán bằng cách phân loại OTC/Rx và nhận diện các trường hợp cần dược sĩ. Quy trình 3 bổ sung lớp tư vấn chuyên môn trước khi đơn được chuyển sang các bước vận hành O2O như kiểm tra tồn kho, chọn nhà thuốc xử lý, xác nhận thanh toán, soạn hàng và giao nhận.

Khi vẽ BPMN, có thể nối ba quy trình này bằng message flow hoặc sequence flow tùy mức chi tiết của sơ đồ. Nếu tách thành ba BPMN riêng, đầu ra của quy trình trước nên được thể hiện rõ là data object đầu vào của quy trình sau. Nếu vẽ trong một BPMN tổng thể, trạng thái `Mới tiếp nhận`, `OTC thuần`, `Cần dược sĩ`, `Yêu cầu bổ sung/Từ chối` và `Sản phẩm đã xác nhận` nên được dùng làm các mốc trạng thái chính.

## 7.5. Ghi chú cho nhóm khi chuyển sang BPMN

- Mỗi quy trình nên có start event và end event rõ ràng, tránh để luồng xử lý kết thúc mơ hồ.
- Gateway nên đặt dưới dạng câu hỏi nghiệp vụ, ví dụ "Thông tin đã đủ chưa?", "Đơn có Rx không?", "Khách chấp nhận sản phẩm thay thế không?".
- Data object nên gắn gần activity sử dụng dữ liệu, không chỉ liệt kê ở đầu sơ đồ.
- Automation point có thể mô hình hóa bằng service task, business rule task hoặc script task tùy công cụ vẽ.
- Text annotation nên ngắn, tập trung vào ràng buộc dược phẩm, tuân thủ và giới hạn tư vấn.
- Các trạng thái ngoại lệ như thiếu thông tin, toa mờ, khách không phản hồi hoặc khuyến nghị đi khám cần có nhánh riêng để quy trình không bị hiểu là luôn bán thành công.
