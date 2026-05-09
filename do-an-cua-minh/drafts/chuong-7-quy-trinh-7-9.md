# Bản Thảo Chương 7 - Quy Trình 7-9

Đề tài: **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

Ghi chú: Phần này là bản nháp cho Chương 7, tập trung vào ba quy trình cuối của chuỗi bán thuốc OTC đa kênh. Nội dung được xây dựng theo hướng mô hình hóa BPMN từ dữ liệu công khai và logic vận hành bán lẻ dược phẩm O2O, không khẳng định là quy trình nội bộ chính thức của FPT Long Châu.

## 7. Bàn giao giao hàng hoặc chuẩn bị nhận tại nhà thuốc

### Mục tiêu

Mục tiêu của quy trình là chuyển đơn hàng đã soạn, kiểm tra và đóng gói sang giai đoạn thực thi giao nhận. Ở bước này, đơn hàng không còn chỉ là một bản ghi trong hệ thống quản lý đơn hàng, mà đã trở thành một kiện hàng hoặc gói hàng cụ thể cần được bàn giao có kiểm soát cho đơn vị giao hàng, hoặc được đặt vào trạng thái sẵn sàng để khách hàng đến nhận tại nhà thuốc.

Đối với mô hình Long Châu OTC O2O, quy trình này có vai trò quan trọng vì đây là điểm handoff giữa nhà thuốc/kho xử lý đơn và tác nhân giao nhận hoặc quầy pick-up. Nếu bàn giao không rõ ràng, đơn hàng có thể bị chậm, thất lạc, sai trạng thái, hoặc khách hàng không nhận được thông tin chính xác về thời gian nhận hàng.

### Tác nhân / Pool-Lane

Trong BPMN, quy trình có thể được mô hình hóa với một pool chính là **quy trình xử lý đơn OTC O2O**, chia thành các lane sau:

| Lane | Vai trò nghiệp vụ |
|---|---|
| Nhà thuốc/kho xử lý | Kiểm tra kiện hàng đã đóng gói, tạo hoặc xác nhận manifest bàn giao, chuyển hàng cho shipper hoặc đưa vào khu vực chờ khách nhận |
| Đơn vị giao hàng/shipper | Tiếp nhận kiện hàng, xác nhận mã vận đơn, cập nhật trạng thái lấy hàng và thực hiện giao theo lịch hẹn |
| Khách hàng | Nhận thông báo giao hàng hoặc thông báo sẵn sàng nhận tại nhà thuốc; cung cấp OTP hoặc thông tin xác nhận khi cần |
| OMS/CRM Long Châu | Lưu trạng thái đơn, gửi thông báo, đồng bộ tracking và ghi nhận thời gian bàn giao |

### Dữ liệu đầu vào / Data Objects

Các data object chính của quy trình gồm:

- Đơn hàng đã đóng gói.
- Phiếu soạn hàng và phiếu kiểm tra thuốc.
- Manifest bàn giao.
- Mã vận đơn hoặc mã nhận hàng tại nhà thuốc.
- OTP nhận hàng.
- Thông tin khách hàng và số điện thoại liên hệ.
- Địa chỉ giao hàng hoặc nhà thuốc nhận hàng.
- Thời gian hẹn giao/nhận.
- Trạng thái thanh toán, đặc biệt với đơn COD hoặc đơn đã thanh toán trước.

Các data object này nên được gắn vào activity tương ứng trong BPMN, ví dụ manifest gắn với tác vụ "Tạo manifest bàn giao", OTP gắn với tác vụ "Gửi thông báo nhận hàng", và mã vận đơn gắn với tác vụ "Cập nhật tracking".

### Luồng xử lý mô tả bằng văn

Quy trình bắt đầu khi nhà thuốc hoặc kho xác nhận đơn đã được soạn, kiểm tra và đóng gói đạt yêu cầu. Hệ thống OMS chuyển đơn sang trạng thái chờ bàn giao. Tại đây, quy trình tách thành hai hướng tùy theo phương thức nhận hàng mà khách hàng đã chọn ở các bước trước.

Nếu khách chọn giao tận nơi, nhân viên nhà thuốc/kho kiểm tra lại thông tin địa chỉ, số điện thoại, hình thức thanh toán và thời gian giao dự kiến. Hệ thống tạo mã vận đơn hoặc gọi API của đối tác giao hàng để đặt chuyến. Sau khi có mã vận đơn, nhân viên in hoặc xác nhận nhãn giao hàng, đưa kiện hàng vào khu vực chờ shipper và tạo manifest bàn giao. Khi shipper đến nhận, nhân viên đối chiếu mã đơn, mã vận đơn, số kiện và tình trạng bao bì. Nếu thông tin khớp, shipper xác nhận lấy hàng, OMS cập nhật đơn sang trạng thái `Đang giao` và CRM gửi thông báo tracking cho khách hàng.

Nếu khách chọn click-and-collect, nhà thuốc không bàn giao cho shipper mà đưa gói hàng vào khu vực chờ khách nhận. Hệ thống tạo mã nhận hàng hoặc OTP, ghi nhận thời gian giữ đơn, đồng thời gửi thông báo cho khách rằng đơn đã sẵn sàng nhận tại nhà thuốc. Khi khách đến, quầy nhận hàng dùng mã đơn, số điện thoại hoặc OTP để tra cứu và đối chiếu. Việc giao thực tế cho khách sẽ được xử lý tiếp ở quy trình 8.

Trong trường hợp shipper không đến nhận đúng thời gian, hệ thống cần ghi nhận ngoại lệ và kích hoạt nhắc việc cho nhà thuốc hoặc bộ phận điều phối. Tùy mức độ trễ, quy trình có thể tiếp tục chờ shipper, gọi lại đơn vị giao hàng, đổi đối tác giao hàng, hoặc liên hệ khách để cập nhật lại thời gian giao. Với đơn click-and-collect, nếu khách không đến trong khoảng thời gian giữ đơn, quy trình chưa kết thúc ngay mà cần chuyển sang nhánh theo dõi quá hạn ở quy trình 8.

### Gateway / Điểm quyết định

Các gateway chính khi vẽ BPMN gồm:

- **Khách chọn giao tận nơi hay nhận tại nhà thuốc?** Gateway này tách luồng giao hàng và luồng click-and-collect.
- **Đơn vị giao hàng nhận đơn đúng hạn không?** Nếu có, đơn chuyển sang `Đang giao`; nếu không, tạo nhánh ngoại lệ để nhắc điều phối hoặc đổi lịch.
- **Thông tin bàn giao có khớp không?** Nếu mã vận đơn, số kiện hoặc trạng thái bao bì không khớp, nhân viên phải dừng bàn giao và kiểm tra lại.
- **Đơn có yêu cầu COD không?** Nếu có, thông tin thu hộ phải được chuyển rõ cho shipper và đối soát sau giao.
- **OTP/thông báo nhận hàng đã gửi thành công chưa?** Nếu thất bại, hệ thống cần retry hoặc chuyển cho CSKH liên hệ thủ công.

### Đầu ra

Đầu ra của quy trình là một trong các trạng thái sau:

- Đơn giao tận nơi được chuyển sang trạng thái `Đang giao`.
- Đơn click-and-collect được chuyển sang trạng thái `Sẵn sàng nhận tại nhà thuốc`.
- Đơn phát sinh ngoại lệ bàn giao, ví dụ shipper chưa nhận, sai mã vận đơn, sai số kiện, không gửi được thông báo cho khách hoặc cần đổi lịch giao.

Kèm theo trạng thái đơn, hệ thống cần lưu thời điểm bàn giao, người thực hiện, mã vận đơn hoặc mã nhận hàng, thông tin đối tác giao hàng và ghi chú ngoại lệ nếu có.

### Automation Point

Các điểm có thể tự động hóa gồm:

- Tự động gọi API đơn vị giao hàng để tạo mã vận đơn và lấy thời gian giao dự kiến.
- Tự động sinh manifest bàn giao theo ca, theo nhà thuốc hoặc theo đối tác giao hàng.
- Tự động gửi OTP, SMS, push notification hoặc tin nhắn Zalo/app cho khách hàng.
- Tự động cập nhật trạng thái từ `Đã đóng gói` sang `Đang giao` hoặc `Sẵn sàng nhận tại nhà thuốc` khi điều kiện bàn giao hoàn tất.
- Tự động cảnh báo nếu shipper chưa nhận đơn sau một ngưỡng thời gian.
- Tự động đồng bộ tracking giữa OMS, CRM và kênh khách hàng.

### Text Annotation gợi ý cho BPMN

- "Đây là điểm handoff giữa nhà thuốc/kho và giao vận hoặc quầy nhận hàng; mọi bàn giao cần có mã đơn, thời điểm và người xác nhận."
- "Khách có thể nhận thông báo hẹn giờ giao hoặc mã nhận hàng tùy hình thức giao tận nơi/click-and-collect."
- "Nếu shipper không nhận đúng hạn, quy trình không được tự đóng mà phải chuyển sang nhánh ngoại lệ để điều phối lại."

## 8. Hoàn tất giao hàng/click-and-collect và xác nhận sau bán

### Mục tiêu

Mục tiêu của quy trình là xác nhận việc khách hàng đã nhận đúng hàng, xử lý thu COD nếu có, cập nhật bằng chứng giao nhận và đóng vòng đời đơn hàng ở mức vận hành. Đây là bước biến trạng thái "đang giao" hoặc "sẵn sàng nhận" thành kết quả cuối cùng: giao thành công, nhận tại nhà thuốc thành công, giao thất bại, khách từ chối nhận hoặc đơn cần hoàn về.

Trong bối cảnh bán thuốc OTC O2O, hoàn tất giao nhận không chỉ là xác nhận logistics. Quy trình còn cần bảo đảm khách hàng nhận đúng sản phẩm, có hướng dẫn sử dụng cần thiết, được thông báo kênh hỗ trợ sau bán và có cơ hội phản hồi chất lượng dịch vụ.

### Tác nhân / Pool-Lane

Các lane đề xuất cho BPMN gồm:

| Lane | Vai trò nghiệp vụ |
|---|---|
| Shipper/đơn vị giao hàng | Giao hàng tận nơi, xác nhận OTP/POD, thu COD nếu có và cập nhật kết quả giao |
| Quầy nhận tại nhà thuốc | Xác minh khách đến nhận, đối chiếu OTP/mã đơn, bàn giao hàng và cập nhật trạng thái nhận thành công |
| Khách hàng | Nhận hàng, kiểm tra sơ bộ, xác nhận OTP hoặc ký nhận, thanh toán COD nếu có |
| OMS/CRM Long Châu | Cập nhật trạng thái cuối, lưu bằng chứng giao nhận, kích hoạt tin nhắn sau bán và tạo ngoại lệ khi giao thất bại |
| CSKH | Liên hệ khách trong các trường hợp vắng mặt, từ chối nhận, đánh giá thấp hoặc cần tư vấn thêm |

### Dữ liệu đầu vào / Data Objects

Các data object chính gồm:

- Đơn hàng ở trạng thái `Đang giao` hoặc `Sẵn sàng nhận tại nhà thuốc`.
- Mã vận đơn hoặc mã nhận hàng.
- OTP/POD.
- Ảnh bằng chứng giao hàng hoặc chữ ký điện tử nếu có.
- Biên nhận COD.
- Thông tin thanh toán trước hoặc thu hộ.
- Thời điểm hoàn tất giao/nhận.
- Hướng dẫn sử dụng hoặc nội dung tư vấn sau bán.
- Đánh giá dịch vụ của khách hàng.

### Luồng xử lý mô tả bằng văn

Quy trình bắt đầu sau khi đơn đã được bàn giao cho shipper hoặc đã được nhà thuốc đánh dấu sẵn sàng cho khách đến nhận. Với luồng giao tận nơi, shipper di chuyển đến địa chỉ khách hàng theo thông tin trên mã vận đơn. Trước khi giao, shipper có thể gọi điện xác nhận hoặc hệ thống tự gửi thông báo nhắc khách chuẩn bị nhận hàng. Khi gặp khách, shipper đối chiếu thông tin người nhận, yêu cầu OTP hoặc xác nhận nhận hàng, sau đó bàn giao gói hàng. Nếu đơn là COD, shipper thu tiền theo số tiền hệ thống ghi nhận, tạo biên nhận và cập nhật trạng thái thu hộ.

Sau khi khách nhận hàng, shipper cập nhật ePOD, có thể gồm thời điểm giao, ảnh xác nhận, chữ ký điện tử hoặc mã OTP. OMS nhận kết quả từ đơn vị giao hàng và chuyển đơn sang trạng thái `Hoàn tất`. CRM sau đó kích hoạt thông điệp sau bán như hướng dẫn sử dụng cơ bản, lời nhắc đọc kỹ thông tin trên bao bì, thông tin liên hệ dược sĩ/CSKH và yêu cầu đánh giá trải nghiệm.

Với luồng click-and-collect, khách đến nhà thuốc đã chọn để nhận đơn. Nhân viên quầy nhận tra cứu mã đơn hoặc số điện thoại, yêu cầu OTP nếu hệ thống đã gửi trước đó, sau đó đối chiếu tên khách, sản phẩm và trạng thái thanh toán. Nếu thông tin hợp lệ, nhân viên bàn giao hàng cho khách. Trường hợp khách cần hỏi thêm về cách dùng, dược sĩ tại nhà thuốc có thể tư vấn ngắn trước khi khách rời quầy. Sau khi bàn giao, POS/OMS cập nhật đơn sang trạng thái `Hoàn tất nhận tại nhà thuốc`.

Nếu giao hàng không thành công vì khách vắng mặt, sai địa chỉ, không liên hệ được hoặc khách hẹn lại, quy trình không đóng đơn ngay. Hệ thống cần cập nhật lý do giao thất bại và chuyển sang nhánh xử lý lại. CSKH hoặc đơn vị giao hàng liên hệ khách để xác nhận có giao lại hay không. Nếu khách đồng ý, đơn được đặt lịch giao lại. Nếu khách từ chối nhận hoặc quá số lần giao theo quy định, đơn chuyển sang trạng thái hoàn về nhà thuốc/kho và có thể tạo ticket sau bán hoặc ticket hủy/hoàn tiền.

Với đơn click-and-collect, nếu khách không đến nhận trong thời gian giữ đơn, OMS cần nhắc khách trước khi quá hạn. Sau thời gian quá hạn, nhà thuốc có thể chuyển đơn sang trạng thái chưa nhận/quá hạn, giải phóng tồn kho hoặc chuyển sang quy trình hủy/hoàn tiền tùy trạng thái thanh toán.

### Gateway / Điểm quyết định

Các gateway chính gồm:

- **Giao tận nơi hay nhận tại nhà thuốc?** Gateway xác định tác nhân thực hiện hoàn tất giao nhận.
- **Khách có mặt và xác nhận được danh tính không?** Nếu có, tiếp tục giao; nếu không, chuyển nhánh giao thất bại hoặc hẹn lại.
- **OTP/POD hợp lệ không?** Nếu hợp lệ, cập nhật giao thành công; nếu không, yêu cầu xác minh lại.
- **Đơn có COD không?** Nếu có, cần thu tiền và ghi nhận biên nhận trước khi hoàn tất.
- **Khách nhận hàng hay từ chối nhận?** Nếu từ chối, hệ thống ghi lý do và chuyển sang hoàn về/ticket xử lý.
- **Đơn click-and-collect có quá thời gian giữ đơn không?** Nếu quá hạn, tạo nhắc việc hoặc chuyển ngoại lệ.
- **Sau giao có đánh giá xấu hoặc yêu cầu hỗ trợ không?** Nếu có, tạo ticket CSKH ở quy trình 9.

### Đầu ra

Đầu ra của quy trình gồm:

- Đơn hoàn tất giao tận nơi, có bằng chứng giao hàng và trạng thái thanh toán/thu COD rõ ràng.
- Đơn hoàn tất click-and-collect tại nhà thuốc.
- Đơn giao thất bại nhưng còn khả năng giao lại.
- Đơn bị từ chối nhận hoặc quá hạn nhận, cần hoàn về, hủy hoặc hoàn tiền.
- Tin nhắn sau bán đã được gửi cho khách hàng.
- Ticket CSKH được tạo nếu có đánh giá xấu, giao thất bại nhiều lần hoặc khách cần hỗ trợ thêm.

### Automation Point

Các điểm có thể tự động hóa gồm:

- Đồng bộ ePOD từ đối tác giao hàng về OMS theo thời gian gần thực.
- Tự động đóng đơn khi có đủ điều kiện: giao thành công, POD hợp lệ, COD đã ghi nhận hoặc đơn đã thanh toán trước.
- Tự động gửi hướng dẫn sử dụng, thông tin hỗ trợ và lời mời đánh giá dịch vụ sau khi đơn hoàn tất.
- Tự động tạo nhắc việc nếu khách vắng mặt, giao thất bại hoặc click-and-collect gần quá hạn.
- Tự động tạo ticket CSKH khi khách đánh giá thấp hoặc phản hồi có từ khóa tiêu cực.
- Tự động chuyển trạng thái hoàn về nếu quá số lần giao hoặc quá thời gian giữ đơn.

### Text Annotation gợi ý cho BPMN

- "Hoàn tất giao nhận chỉ được ghi nhận khi có OTP/POD hợp lệ hoặc xác nhận tại quầy nhận."
- "Nếu giao lần đầu không thành công, cần liên hệ khách hàng để sắp xếp lại lịch giao trước khi hoàn về."
- "Sau khi đơn hoàn tất, hệ thống kích hoạt thông điệp sau bán: hướng dẫn sử dụng, kênh tư vấn dược sĩ và đánh giá dịch vụ."

## 9. Xử lý đổi trả, khiếu nại và tư vấn sau bán

### Mục tiêu

Mục tiêu của quy trình là tiếp nhận và xử lý các phát sinh sau khi khách đã nhận hàng hoặc sau khi quy trình giao nhận gặp ngoại lệ. Các phát sinh có thể gồm yêu cầu đổi trả, hoàn tiền, khiếu nại về chất lượng sản phẩm, sai sản phẩm, thiếu hàng, giao hàng chậm, thái độ phục vụ, hoặc nhu cầu được dược sĩ tư vấn thêm về cách dùng thuốc OTC.

Đây là quy trình thể hiện rõ đặc thù của bán lẻ dược phẩm. Với hàng hóa thông thường, đổi trả chủ yếu là vấn đề dịch vụ và tài chính. Với thuốc và sản phẩm chăm sóc sức khỏe, xử lý sau bán còn liên quan đến an toàn người dùng, điều kiện bảo quản, truy xuất lô hàng, chính sách đổi trả và trách nhiệm tư vấn chuyên môn.

### Tác nhân / Pool-Lane

Các lane đề xuất gồm:

| Lane | Vai trò nghiệp vụ |
|---|---|
| Khách hàng | Gửi yêu cầu đổi trả, khiếu nại, hình ảnh sản phẩm, hóa đơn hoặc yêu cầu tư vấn sau bán |
| CSKH | Tiếp nhận ticket, xác minh thông tin, phân loại sự cố, theo dõi SLA và phản hồi khách |
| Dược sĩ | Tư vấn cách dùng, kiểm tra phản ánh liên quan đến thuốc, đánh giá rủi ro sử dụng và đề xuất hướng xử lý chuyên môn |
| Nhà thuốc/kho xử lý | Kiểm tra đơn gốc, đối chiếu sản phẩm, tiếp nhận hàng đổi trả nếu đủ điều kiện |
| Đối tác giao hàng | Cung cấp thông tin giao vận, POD, thời gian giao, lý do giao thất bại hoặc tình trạng hư hỏng trong vận chuyển |
| OMS/CRM | Lưu ticket, lịch sử đơn hàng, trạng thái xử lý, quyết định hoàn tiền/đổi hàng và kết quả đóng ticket |

### Dữ liệu đầu vào / Data Objects

Các data object chính gồm:

- Ticket khiếu nại hoặc yêu cầu sau bán.
- Đơn hàng gốc và hóa đơn.
- Lịch sử giao hàng/POD.
- Ảnh sản phẩm, bao bì, tem nhãn, lô hàng và hạn dùng.
- Chính sách đổi trả áp dụng tại thời điểm xử lý.
- Transcript chat/call với khách hàng.
- Phiếu tư vấn dược sĩ nếu có vấn đề liên quan đến cách dùng thuốc.
- Biên bản xử lý, phiếu đổi hàng hoặc yêu cầu hoàn tiền.
- Mức độ ưu tiên/SLA ticket.

### Luồng xử lý mô tả bằng văn

Quy trình bắt đầu khi khách hàng chủ động liên hệ qua tổng đài, chat, app, website hoặc nhà thuốc, hoặc khi hệ thống tự tạo ticket từ một tín hiệu bất thường như giao thất bại, khách đánh giá thấp, phản hồi tiêu cực hoặc đơn bị hoàn về. CSKH tiếp nhận yêu cầu, tra cứu đơn hàng gốc và xác minh thông tin cơ bản gồm mã đơn, sản phẩm, ngày nhận hàng, trạng thái thanh toán và nội dung khách phản ánh.

Sau khi xác minh, CSKH phân loại ticket thành các nhóm chính: đổi trả/hoàn tiền, khiếu nại giao vận, khiếu nại sai hoặc thiếu sản phẩm, phản ánh chất lượng sản phẩm, hoặc tư vấn sau bán. Với yêu cầu tư vấn sử dụng thuốc OTC, CSKH chuyển ticket sang dược sĩ. Dược sĩ xem thông tin sản phẩm, nội dung khách mô tả và lịch sử tư vấn nếu có, sau đó đưa ra hướng dẫn phù hợp trong phạm vi tư vấn dược. Nếu khách mô tả dấu hiệu bất thường hoặc có yếu tố rủi ro, dược sĩ cần khuyến nghị khách đến cơ sở y tế thay vì chỉ xử lý như một phản hồi dịch vụ.

Với yêu cầu đổi trả hoặc hoàn tiền, CSKH kiểm tra điều kiện theo chính sách: thời hạn yêu cầu, tình trạng bao bì, hóa đơn, nhóm sản phẩm được phép đổi trả và lý do đổi trả. Nếu yêu cầu đủ điều kiện, hệ thống tạo phiếu đổi trả. Nhà thuốc hoặc kho tiếp nhận sản phẩm hoàn về, kiểm tra tình trạng thực tế và đối chiếu với ảnh/ghi chú của khách. Sau đó quy trình chuyển sang một trong các hướng: đổi sản phẩm mới, hoàn tiền, cấp voucher/chính sách hỗ trợ, hoặc từ chối đổi trả với lý do rõ ràng.

Với khiếu nại giao vận, CSKH đối chiếu POD, tracking, thời điểm giao, người nhận và thông tin từ đối tác giao hàng. Nếu lỗi thuộc giao vận như giao chậm, hư hỏng trong vận chuyển hoặc giao sai địa chỉ, ticket được chuyển cho đối tác giao hàng để xác minh và phản hồi. Tùy kết quả, Long Châu có thể hỗ trợ giao lại, đổi hàng, hoàn tiền hoặc xin lỗi khách hàng theo chính sách dịch vụ.

Với phản ánh chất lượng sản phẩm, quy trình cần thận trọng hơn. CSKH thu thập ảnh sản phẩm, tem nhãn, số lô, hạn dùng và điều kiện bảo quản sau khi khách nhận hàng. Dược sĩ hoặc bộ phận phụ trách chất lượng đánh giá mức độ nghiêm trọng. Nếu chỉ là thắc mắc về cách dùng hoặc cảm nhận thông thường, ticket có thể xử lý bằng tư vấn. Nếu có dấu hiệu lỗi sản phẩm, sai lô, hư hỏng hoặc nghi ngờ ảnh hưởng an toàn, ticket cần được escalated cho quản lý/chất lượng để xử lý theo quy trình kiểm soát riêng.

Sau khi có kết quả xử lý, CSKH phản hồi khách bằng kênh phù hợp, cập nhật biên bản xử lý và đóng ticket khi khách đã được thông báo. Nếu khách không đồng ý với kết quả, ticket có thể được mở lại hoặc escalated lên cấp quản lý. Sau khi đóng, dữ liệu ticket được dùng để phân tích nguyên nhân lặp lại, ví dụ nhà thuốc thường giao thiếu, đối tác giao hàng hay trễ, hoặc một SKU có nhiều phản ánh về bao bì.

### Gateway / Điểm quyết định

Các gateway chính gồm:

- **Yêu cầu thuộc loại nào?** Phân nhánh đổi trả/hoàn tiền, khiếu nại giao vận, phản ánh sản phẩm, tư vấn sau bán hoặc vấn đề khác.
- **Có tra cứu được đơn hàng gốc không?** Nếu không, CSKH cần xác minh thủ công trước khi tiếp tục.
- **Yêu cầu đổi trả có đủ điều kiện không?** Dựa trên hóa đơn, thời hạn, tình trạng sản phẩm, nhóm sản phẩm và lý do đổi trả.
- **Vấn đề có liên quan đến chuyên môn dược không?** Nếu có, chuyển dược sĩ tư vấn hoặc đánh giá rủi ro.
- **Có dấu hiệu ảnh hưởng an toàn/chất lượng sản phẩm không?** Nếu có, escalate đến quản lý hoặc bộ phận chất lượng.
- **Lỗi thuộc nhà thuốc, giao vận, khách hàng hay sản phẩm?** Gateway này quyết định bên chịu trách nhiệm và phương án xử lý.
- **Khách đồng ý với kết quả xử lý không?** Nếu đồng ý, đóng ticket; nếu không, mở lại hoặc chuyển cấp cao hơn.

### Đầu ra

Đầu ra của quy trình có thể gồm:

- Ticket đóng với kết quả đổi hàng.
- Ticket đóng với kết quả hoàn tiền hoặc hoàn một phần.
- Ticket đóng với kết quả tư vấn sau bán hoàn tất.
- Ticket bị từ chối đổi trả nhưng có lý do và bằng chứng rõ ràng.
- Ticket escalated đến quản lý, bộ phận chất lượng hoặc đối tác giao hàng.
- Dữ liệu phản hồi được lưu vào CRM để phân tích chất lượng dịch vụ, chất lượng giao hàng và vấn đề sản phẩm.

### Automation Point

Các điểm có thể tự động hóa gồm:

- Tự động tạo ticket khi đơn giao thất bại nhiều lần, đơn bị hoàn về, khách đánh giá thấp hoặc có phản hồi tiêu cực.
- Tự động định tuyến ticket theo loại sự cố: giao vận, đổi trả, tư vấn dược, chất lượng sản phẩm hoặc thanh toán/hoàn tiền.
- Tự động kiểm tra điều kiện cơ bản của yêu cầu đổi trả dựa trên ngày mua, nhóm sản phẩm, hóa đơn và trạng thái đơn.
- Tự động gắn SLA timer theo mức độ ưu tiên, ví dụ ticket chất lượng sản phẩm có thời hạn phản hồi ngắn hơn ticket tư vấn thông thường.
- Tự động nhắc CSKH hoặc dược sĩ khi ticket gần quá hạn.
- Tự động tổng hợp lý do khiếu nại theo SKU, nhà thuốc, đối tác giao hàng và khu vực để hỗ trợ cải tiến quy trình.

### Text Annotation gợi ý cho BPMN

- "Chính sách đổi trả có thể có giới hạn theo thời gian, tình trạng sản phẩm và nhóm hàng; cần kiểm tra chính sách tại thời điểm xử lý."
- "Tư vấn sau bán không thay thế chẩn đoán y khoa; trường hợp có dấu hiệu rủi ro cần khuyến nghị khách đến cơ sở y tế."
- "Ticket chất lượng sản phẩm cần lưu ảnh, hóa đơn, số lô và hạn dùng để phục vụ truy xuất."
- "Khi khách không đồng ý với kết quả xử lý, ticket không nên đóng ngay mà cần nhánh escalate."

## Gợi ý liên kết ba quy trình trong BPMN tổng thể

Ba quy trình 7, 8 và 9 có thể được đặt nối tiếp trong BPMN tổng thể của chuỗi OTC O2O. Quy trình 7 tạo ra trạng thái `Đang giao` hoặc `Sẵn sàng nhận tại nhà thuốc`. Quy trình 8 tiêu thụ hai trạng thái này để xác nhận kết quả giao/nhận, đồng thời tạo ra các trạng thái cuối như `Hoàn tất`, `Giao thất bại`, `Từ chối nhận` hoặc `Quá hạn nhận`. Quy trình 9 được kích hoạt khi có yêu cầu sau bán hoặc khi quy trình 8 sinh ngoại lệ cần xử lý bằng ticket.

Khi vẽ BPMN, nhóm có thể dùng message flow giữa khách hàng, đối tác giao hàng và hệ thống Long Châu; dùng exclusive gateway cho các nhánh giao tận nơi/click-and-collect, giao thành công/giao thất bại, đủ điều kiện/không đủ điều kiện đổi trả; và dùng data object để thể hiện các chứng từ như mã vận đơn, OTP/POD, biên nhận COD, ticket khiếu nại và phiếu đổi trả.
