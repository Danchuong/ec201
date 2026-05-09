# Bản Nháp Chương 7 - Quy Trình 4 Đến 6

Đề tài: **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

Ghi chú phạm vi: phần bản nháp này trình bày ba quy trình giữa của chuỗi bán thuốc OTC đa kênh. Các bước được mô tả ở mức học thuật và suy luận hợp lý dựa trên mô hình O2O của chuỗi nhà thuốc, không khẳng định là quy trình vận hành nội bộ chính thức của FPT Long Châu.

## 7.4. Kiểm tra tồn kho và chọn điểm xử lý đơn

### Mục tiêu

Mục tiêu của quy trình là xác định nhà thuốc, kho hoặc hub phù hợp nhất để xử lý đơn hàng OTC đã được xác nhận về mặt sản phẩm. Quy trình cần bảo đảm ba yêu cầu: có đủ hàng để đáp ứng đơn, điểm xử lý có vị trí phù hợp với hình thức nhận hàng hoặc giao hàng O2O, và thời gian xử lý không vượt quá cam kết dịch vụ với khách hàng.

Trong bối cảnh FPT Long Châu vận hành mạng lưới nhà thuốc rộng, bước kiểm tra tồn kho không chỉ là kiểm tra còn hay hết hàng. Hệ thống cần xem xét số lượng khả dụng, lô hàng, hạn dùng, điều kiện bảo quản, khoảng cách từ điểm xử lý đến khách hàng, năng lực xử lý tại cửa hàng và trạng thái ưu tiên của đơn.

### Tác nhân / pool-lane

- **Khách hàng**: cung cấp địa chỉ nhận hàng hoặc lựa chọn nhận tại nhà thuốc.
- **OMS Long Châu**: tiếp nhận danh mục sản phẩm đã xác nhận, kiểm tra tồn kho và đề xuất điểm xử lý.
- **Nhà thuốc gần khách hàng**: xác nhận khả năng chuẩn bị đơn từ tồn kho tại cửa hàng.
- **Kho/Hub**: hỗ trợ xử lý khi nhà thuốc gần nhất thiếu hàng hoặc cần chuyển hàng.
- **Dược sĩ cửa hàng**: tham gia xác nhận điều kiện hàng hóa nếu sản phẩm có yêu cầu kiểm tra chuyên môn trước khi soạn.

### Dữ liệu đầu vào / data objects

- Danh sách SKU OTC đã được khách hàng xác nhận.
- Số lượng cần mua theo từng SKU.
- Dữ liệu tồn kho real-time tại nhà thuốc, kho hoặc hub.
- Thông tin lô hàng và hạn dùng.
- Địa chỉ giao hàng hoặc nhà thuốc khách chọn để nhận hàng.
- SLA giao hàng hoặc thời gian hẹn nhận.
- Danh sách đơn ưu tiên, ví dụ đơn cần giao nhanh hoặc đơn khách đã chờ xác nhận.
- Trạng thái tư vấn dược sĩ từ quy trình trước, nếu có.

### Luồng xử lý mô tả bằng văn

Sau khi danh mục sản phẩm được xác nhận, OMS nhận dữ liệu đơn hàng và kích hoạt bước kiểm tra tồn kho. Hệ thống trước hết tra cứu các điểm bán hoặc điểm xử lý gần địa chỉ khách hàng. Với đơn khách chọn nhận tại nhà thuốc, hệ thống ưu tiên nhà thuốc đã được khách chọn. Với đơn giao tận nơi, hệ thống ưu tiên điểm xử lý có khoảng cách ngắn, đủ tồn kho và có khả năng bàn giao cho đơn vị giao nhận trong thời gian phù hợp.

OMS đối chiếu từng SKU với tồn kho khả dụng. Tồn kho khả dụng được hiểu là lượng hàng có thể bán cho đơn này sau khi loại trừ hàng đã giữ cho đơn khác, hàng chưa đủ điều kiện bán, hàng gần hết hạn theo ngưỡng kiểm soát hoặc hàng đang trong trạng thái kiểm tra. Nếu nhà thuốc gần nhất có đủ toàn bộ SKU, hệ thống đề xuất nhà thuốc này làm điểm xử lý chính và giữ tồn kho tạm thời cho đơn.

Nếu nhà thuốc gần nhất chỉ có một phần hàng, quy trình chuyển sang đánh giá phương án xử lý ngoại lệ. OMS có thể tìm nhà thuốc khác có đủ hàng, đề xuất chuyển xử lý sang kho/hub, hoặc tách đơn nếu chính sách vận hành cho phép. Với đơn thuốc OTC, việc tách đơn cần được cân nhắc vì có thể làm tăng chi phí giao hàng, kéo dài thời gian nhận hàng và làm khách hàng khó theo dõi đơn.

Sau khi tìm được điểm xử lý phù hợp, hệ thống ghi nhận nhà thuốc/kho chịu trách nhiệm, khóa tạm thời số lượng hàng tương ứng và chuyển đơn sang bước xác nhận thanh toán. Nếu không tìm được điểm xử lý đáp ứng SLA, OMS tạo trạng thái ngoại lệ để nhân viên hoặc dược sĩ cửa hàng liên hệ khách hàng, thông báo thiếu hàng, đề xuất sản phẩm thay thế, hẹn thời gian xử lý khác hoặc hủy phần hàng không đáp ứng.

### Gateway / điểm quyết định

- **Nhà thuốc gần nhất có đủ hàng không?** Nếu có, chọn nhà thuốc đó và giữ tồn kho tạm thời. Nếu không, kiểm tra điểm xử lý thay thế.
- **Có điểm xử lý khác đáp ứng đủ SKU và SLA không?** Nếu có, chuyển routing sang điểm đó. Nếu không, chuyển sang nhánh thiếu tồn kho.
- **Đơn có cần tách đơn hoặc chuyển kho không?** Nếu việc tách đơn phù hợp với SLA và chính sách dịch vụ, hệ thống tạo nhiều tác vụ xử lý. Nếu không phù hợp, cần thông báo lại cho khách.
- **Khách chọn giao hàng hay nhận tại nhà thuốc?** Nếu giao hàng, điểm xử lý phải thuận tiện cho bàn giao giao nhận. Nếu nhận tại nhà thuốc, điểm xử lý phải khớp với điểm khách có thể đến nhận.
- **Hàng có đạt yêu cầu lô và hạn dùng không?** Nếu không đạt, loại khỏi tồn kho khả dụng và tìm lô/SKU thay thế.

### Đầu ra

- Điểm xử lý đơn được chốt, gồm nhà thuốc, kho hoặc hub.
- Tồn kho được giữ tạm thời cho các SKU trong đơn.
- Đơn hàng có trạng thái sẵn sàng chuyển sang xác nhận thanh toán.
- Trường hợp ngoại lệ: phiếu thiếu tồn kho, đề xuất thay thế, yêu cầu chuyển cửa hàng hoặc thông báo cần xác nhận lại với khách hàng.

### Automation point

- **Routing engine** tự động chọn điểm xử lý dựa trên khoảng cách, tồn kho, SLA và hình thức nhận hàng.
- **Giữ tồn tạm thời** để tránh tình trạng cùng một SKU được bán cho nhiều đơn trong lúc chờ thanh toán.
- **Cảnh báo thiếu tồn kho** khi không có điểm xử lý nào đáp ứng đủ SKU.
- **Tạo task bổ sung hàng hoặc chuyển cửa hàng** cho nhân viên vận hành khi đơn cần xử lý thủ công.
- **Gợi ý phương án thay thế** dựa trên nhóm sản phẩm OTC tương đương, nhưng cần có xác nhận của dược sĩ hoặc khách hàng trước khi áp dụng.

### Text annotation gợi ý cho BPMN

"Nếu hàng tạm hết, thời gian giao có thể kéo dài; hệ thống hoặc nhân viên cần thông báo lại cho khách hàng trước khi tiếp tục đơn."

## 7.5. Xác nhận thanh toán và tạo đơn hàng

### Mục tiêu

Mục tiêu của quy trình là chốt phương thức thanh toán, xác nhận nghĩa vụ thanh toán của khách hàng và tạo sales order chính thức trên hệ thống. Sau bước này, đơn không còn là yêu cầu mua hàng ở trạng thái chờ xử lý mà trở thành đơn hàng có mã, có thông tin thanh toán, có điểm xử lý và có cơ sở để chuyển sang soạn hàng.

Đối với mô hình O2O, bước thanh toán cần hỗ trợ nhiều tình huống: khách thanh toán trước qua kênh số, khách chọn COD, khách áp dụng khuyến mãi hoặc điểm thành viên, hoặc khách gặp lỗi thanh toán và cần thử lại. Quy trình cũng phải tránh tạo đơn ở trạng thái sai, ví dụ đã chuyển sang soạn hàng trong khi thanh toán online chưa được xác nhận.

### Tác nhân / pool-lane

- **Khách hàng**: chọn phương thức thanh toán, xác nhận số tiền và thực hiện thanh toán nếu trả trước.
- **Kênh số / giao diện đặt hàng**: hiển thị tổng tiền, khuyến mãi, phí giao hàng và trạng thái thanh toán.
- **Cổng thanh toán / COD**: xử lý giao dịch trả trước hoặc ghi nhận lựa chọn thu tiền khi giao hàng.
- **OMS/POS Long Châu**: tạo sales order, cập nhật trạng thái thanh toán và phát sinh mã xử lý nội bộ.
- **Nhà thuốc/kho xử lý**: nhận đơn đã xác nhận để chuẩn bị soạn hàng.

### Dữ liệu đầu vào / data objects

- Thông tin đơn hàng đã có điểm xử lý.
- Danh sách SKU, số lượng, đơn giá và tổng tiền.
- Phí giao hàng hoặc thông tin miễn phí giao hàng nếu áp dụng.
- Mã khuyến mãi, điểm thành viên hoặc ưu đãi đang được sử dụng.
- Phương thức thanh toán do khách chọn: COD, ví điện tử, thẻ hoặc QR.
- Kết quả xác nhận từ cổng thanh toán.
- Biên nhận thanh toán hoặc trạng thái chờ thu COD.
- Thông tin khách hàng, số điện thoại và địa chỉ nhận hàng.

### Luồng xử lý mô tả bằng văn

Sau khi điểm xử lý và tồn kho tạm thời đã được chốt, hệ thống chuyển đơn sang bước xác nhận thanh toán. Kênh số hiển thị lại toàn bộ thông tin quan trọng gồm sản phẩm, số lượng, giá bán, phí giao hàng, ưu đãi, tổng tiền và hình thức nhận hàng. Khách hàng kiểm tra thông tin và chọn phương thức thanh toán phù hợp.

Nếu khách chọn COD, OMS ghi nhận trạng thái thanh toán là chờ thu khi giao hàng. Hệ thống vẫn có thể tạo sales order vì nghĩa vụ thanh toán sẽ được xử lý ở bước giao hàng. Tuy nhiên, đơn COD cần lưu rõ số tiền cần thu, điểm thu và trách nhiệm đối soát sau khi giao thành công.

Nếu khách chọn trả trước, hệ thống gửi yêu cầu giao dịch đến cổng thanh toán. Trong thời gian chờ phản hồi, đơn nên ở trạng thái chờ thanh toán để tránh chuyển nhầm sang soạn hàng. Khi cổng thanh toán phản hồi thành công, OMS ghi nhận biên nhận, cập nhật trạng thái đã thanh toán và tạo sales order chính thức. Nếu thanh toán thất bại, hệ thống cho phép khách thử lại, đổi phương thức thanh toán hoặc hủy đơn theo giới hạn thời gian giữ tồn.

Trước khi chuyển sang bước soạn hàng, OMS kiểm tra lại các điều kiện tối thiểu: đơn có mã, có điểm xử lý, tồn kho vẫn đang được giữ, phương thức thanh toán hợp lệ và không có cờ cần xác minh thêm. Nếu tất cả điều kiện đạt, đơn được chuyển sang trạng thái "Đang soạn hàng" và thông tin được gửi đến POS/OMS của nhà thuốc hoặc kho. Nếu phát hiện bất thường, ví dụ thanh toán chưa xác nhận hoặc tồn kho tạm đã hết hạn giữ, đơn được đưa vào trạng thái treo để nhân viên xử lý.

### Gateway / điểm quyết định

- **Khách chọn COD hay trả trước?** Nếu COD, hệ thống ghi nhận số tiền cần thu khi giao hàng. Nếu trả trước, hệ thống gọi cổng thanh toán.
- **Thanh toán trả trước thành công hay thất bại?** Nếu thành công, tạo sales order và chuyển bước. Nếu thất bại, cho phép thử lại, đổi phương thức hoặc hủy.
- **Khuyến mãi/điểm thành viên còn hợp lệ không?** Nếu hợp lệ, áp dụng vào tổng tiền. Nếu không, tính lại giá trị đơn và yêu cầu khách xác nhận lại.
- **Đơn có cần xác minh thêm không?** Nếu có dấu hiệu sai lệch giá, sai thông tin khách hàng, vượt giới hạn số lượng hoặc phát sinh cờ tuân thủ, đơn chuyển sang kiểm tra thủ công.
- **Thời gian giữ tồn còn hiệu lực không?** Nếu còn hiệu lực, tiếp tục tạo đơn. Nếu hết hiệu lực, quay lại bước kiểm tra tồn kho.

### Đầu ra

- Sales order đã được tạo trên OMS/POS.
- Mã đơn hàng và mã xử lý nội bộ được sinh ra.
- Trạng thái thanh toán được ghi nhận là đã thanh toán, chờ thu COD, thất bại, bị treo hoặc bị hủy.
- Biên nhận thanh toán được lưu nếu khách trả trước.
- Đơn đủ điều kiện được chuyển sang trạng thái "Đang soạn hàng".

### Automation point

- **Tính tự động tổng tiền** gồm giá bán, phí giao hàng, mã khuyến mãi và điểm thành viên.
- **Gọi cổng thanh toán** và nhận webhook/callback kết quả giao dịch.
- **Retry thanh toán** trong giới hạn thời gian giữ tồn.
- **Tự động tạo sales order** khi thanh toán hợp lệ hoặc COD được xác nhận.
- **Tự động chuyển trạng thái sang "Đang soạn hàng"** khi đơn đã đủ điều kiện.
- **Cảnh báo đơn treo** nếu thanh toán chưa xác nhận, tồn kho hết thời gian giữ hoặc cần xác minh thủ công.

### Text annotation gợi ý cho BPMN

"Long Châu có thể hỗ trợ COD, ví điện tử, thẻ và QR; đơn trả trước chỉ được chuyển sang soạn hàng sau khi hệ thống nhận xác nhận thanh toán thành công."

## 7.6. Soạn hàng, kiểm tra thuốc và đóng gói

### Mục tiêu

Mục tiêu của quy trình là chuẩn bị kiện hàng đúng SKU, đúng số lượng, đúng lô, đúng hạn dùng và phù hợp với hướng dẫn sử dụng trước khi bàn giao cho giao nhận hoặc chuẩn bị cho khách đến nhận tại nhà thuốc. Đây là bước chuyển đơn hàng từ trạng thái dữ liệu trên hệ thống sang sản phẩm vật lý, vì vậy yêu cầu kiểm soát chính xác cao hơn bán lẻ thông thường.

Trong bán thuốc OTC, sai sót ở bước soạn hàng có thể gây ảnh hưởng trực tiếp đến sức khỏe người dùng và uy tín của nhà thuốc. Do đó, quy trình cần kết hợp thao tác của nhân viên với kiểm tra cuối của dược sĩ hoặc người có chuyên môn phù hợp, đặc biệt với sản phẩm cần lưu ý về cách dùng, hạn dùng hoặc điều kiện bảo quản.

### Tác nhân / pool-lane

- **Nhân viên nhà thuốc/kho**: nhận pick list, lấy hàng, quét mã và chuẩn bị đóng gói.
- **Dược sĩ kiểm tra cuối**: đối chiếu thuốc, hàm lượng, dạng dùng, hạn dùng và hướng dẫn sử dụng.
- **POS/OMS Long Châu**: cung cấp pick list, ghi nhận barcode, lô hàng, hạn dùng và trạng thái đơn.
- **Khách hàng**: nhận thông báo khi đơn đã sẵn sàng giao hoặc sẵn sàng nhận tại nhà thuốc.
- **Đơn vị giao nhận hoặc quầy nhận hàng**: nhận kiện hàng ở bước kế tiếp.

### Dữ liệu đầu vào / data objects

- Sales order đã xác nhận.
- Pick list theo từng SKU và số lượng.
- Phiếu kiểm thuốc hoặc checklist kiểm tra cuối.
- Batch/lot và hạn dùng của từng sản phẩm.
- Barcode sản phẩm.
- Tem đơn hàng và mã đơn.
- Hướng dẫn sử dụng hoặc lưu ý tư vấn đã ghi nhận ở bước dược sĩ.
- Thông tin hình thức hoàn tất: giao tận nơi hoặc nhận tại nhà thuốc.

### Luồng xử lý mô tả bằng văn

Khi đơn chuyển sang trạng thái "Đang soạn hàng", POS/OMS gửi pick list đến nhà thuốc hoặc kho được phân công. Nhân viên vận hành nhận danh sách sản phẩm, đi đến vị trí lưu trữ và lấy đúng SKU theo số lượng yêu cầu. Mỗi sản phẩm được quét barcode để đối chiếu với đơn hàng. Nếu barcode không khớp, hệ thống cảnh báo ngay để tránh đưa nhầm thuốc hoặc nhầm quy cách đóng gói vào kiện hàng.

Sau khi lấy hàng, nhân viên kiểm tra lô hàng và hạn dùng. Với sản phẩm OTC, việc kiểm tra hạn dùng cần bảo đảm sản phẩm còn đủ thời gian sử dụng hợp lý cho khách hàng. Nếu lô hàng không đạt ngưỡng kiểm soát, nhân viên phải chọn lô khác hoặc báo ngoại lệ để hệ thống tìm phương án thay thế. Các thông tin lot-expiry nên được ghi nhận lại để phục vụ truy xuất khi có đổi trả, phản ánh chất lượng hoặc yêu cầu sau bán.

Tiếp theo, dược sĩ hoặc nhân sự được phân quyền thực hiện kiểm tra cuối. Nội dung kiểm tra gồm tên thuốc/sản phẩm, hàm lượng, dạng dùng, số lượng, hướng dẫn sử dụng, lưu ý an toàn cơ bản và tính phù hợp với kết quả tư vấn trước đó. Nếu phát hiện sai lệch, đơn được trả lại bước soạn hàng để sửa. Nếu đạt, dược sĩ xác nhận phiếu kiểm thuốc trên hệ thống.

Sau khi kiểm tra đạt, nhân viên đóng gói sản phẩm. Bao bì cần bảo vệ sản phẩm trong quá trình giao, đồng thời gắn tem đơn hàng, mã đơn, thông tin người nhận và các cảnh báo cần thiết. Với đơn nhận tại nhà thuốc, kiện hàng có thể được đặt ở khu vực chờ nhận và gửi thông báo cho khách. Với đơn giao tận nơi, kiện hàng được chuyển sang bước bàn giao cho đơn vị giao nhận.

### Gateway / điểm quyết định

- **Soạn đủ hàng hay thiếu hàng?** Nếu đủ, tiếp tục kiểm tra thuốc. Nếu thiếu, tạo phiếu ngoại lệ và quay lại bước kiểm tra tồn kho hoặc liên hệ khách.
- **Barcode có khớp với pick list không?** Nếu khớp, tiếp tục. Nếu không, nhân viên phải đổi đúng sản phẩm trước khi đóng gói.
- **Lô hàng và hạn dùng có đạt yêu cầu không?** Nếu đạt, ghi nhận lot-expiry. Nếu không đạt, thay batch/SKU phù hợp hoặc chuyển ngoại lệ.
- **Kiểm tra chất lượng cuối có đạt không?** Nếu đạt, cho phép đóng gói. Nếu không đạt, quay lại bước soạn hàng hoặc xin xác nhận từ dược sĩ.
- **Đơn giao hàng hay nhận tại nhà thuốc?** Nếu giao hàng, in tem giao nhận và chuyển sang bàn giao. Nếu nhận tại nhà thuốc, tạo trạng thái sẵn sàng nhận.

### Đầu ra

- Kiện hàng đã được đóng gói đạt chuẩn, sẵn sàng giao hoặc sẵn sàng cho khách nhận tại nhà thuốc.
- Phiếu kiểm thuốc/checklist đã hoàn thành.
- Dữ liệu barcode, batch/lot và hạn dùng được ghi nhận vào đơn.
- Trạng thái đơn được cập nhật sang "Chờ bàn giao giao hàng" hoặc "Sẵn sàng nhận tại nhà thuốc".
- Trường hợp ngoại lệ: phiếu thiếu hàng, sai SKU, sai lô, sản phẩm không đạt kiểm tra hoặc yêu cầu xử lý lại.

### Automation point

- **Quét barcode bắt buộc** để đối chiếu sản phẩm thực tế với pick list.
- **Đối chiếu lot-expiry** để cảnh báo hàng không đạt ngưỡng hạn dùng.
- **Checklist điện tử bắt buộc** trước khi đóng gói.
- **In tem đơn hàng** tự động sau khi kiểm tra cuối đạt.
- **Cập nhật trạng thái đơn** ngay khi kiện hàng được đóng gói xong.
- **Lưu vết người thực hiện và thời điểm kiểm tra** để hỗ trợ truy xuất khi có khiếu nại hoặc đổi trả.

### Text annotation gợi ý cho BPMN

"Hàng đã cắt liều, sản phẩm cần điều kiện bảo quản riêng hoặc sản phẩm có yêu cầu an toàn đặc thù có thể áp dụng điều kiện đổi trả và đóng gói riêng."

## Danh sách file đã thay đổi

- `do-an-cua-minh/drafts/chuong-7-quy-trinh-4-6.md`
