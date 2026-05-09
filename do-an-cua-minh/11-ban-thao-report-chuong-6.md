# Bản Thảo Report - Chương 6

Đề tài: **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

Ghi chú: Đây là bản thảo nội dung, chưa phải bản `.docx` cuối cùng. Chương này là phần tổng thể khung quy trình của doanh nghiệp, làm nền cho Chương 7.

## Chương 6: Business Process Landscape Của FPT Long Châu

### 6.1. Cách tiếp cận xây dựng landscape

Business process landscape của FPT Long Châu được xây dựng theo cách tiếp cận từ tổng quan đến chi tiết. Trước hết, đề tài nhìn FPT Long Châu như một chuỗi bán lẻ dược phẩm và dịch vụ sức khỏe có quy mô lớn, vận hành đồng thời qua nhà thuốc vật lý, website, ứng dụng, tổng đài và các kênh giao hàng. Sau đó, các hoạt động của doanh nghiệp được phân nhóm thành ba lớp quy trình: management processes, core processes và support processes.

Trong phạm vi đề tài, landscape không nhằm mô tả toàn bộ hoạt động nội bộ của Long Châu ở mức chi tiết, mà dùng để xác định vị trí của nhóm quy trình cần phân tích sâu: bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán. Cách phân loại được thực hiện dựa trên ba tiêu chí chính. Thứ nhất, quy trình có trực tiếp tạo giá trị cho khách hàng hay không. Thứ hai, quy trình có vai trò định hướng, kiểm soát hay tuân thủ hay không. Thứ ba, quy trình có chức năng hỗ trợ để các hoạt động bán hàng và chăm sóc khách hàng diễn ra ổn định hay không.

Dữ liệu sử dụng để dựng landscape chủ yếu đến từ báo cáo thường niên FPT Retail 2024, các chính sách công khai của Long Châu về giao hàng, thanh toán, đổi trả và các thông tin công khai trên website. Vì không có quyền truy cập hệ thống nội bộ, một số chi tiết về luồng xử lý, hệ thống quản trị đơn hàng, SLA và phân công nhân sự được suy luận ở mức hợp lý theo logic của bán lẻ dược phẩm đa kênh. [1][2][3][4][5]

| Nhóm quy trình | Process group | Mục tiêu chính | Liên hệ với đề tài OTC O2O và sau bán |
|---|---|---|---|
| Management processes | Quản trị chiến lược bán lẻ dược phẩm đa kênh | Định hướng mở rộng mạng lưới nhà thuốc, kênh số và dịch vụ sức khỏe | Quyết định mức độ ưu tiên cho mô hình online-to-offline |
| Management processes | Quản trị danh mục sản phẩm và dịch vụ | Kiểm soát danh mục thuốc OTC, Rx, thiết bị y tế và dịch vụ liên quan | Là cơ sở để phân loại sản phẩm được bán trực tuyến hay cần xử lý tại nhà thuốc |
| Management processes | Quản trị tuân thủ dược và an toàn người dùng | Bảo đảm hoạt động bán thuốc phù hợp quy định và giảm rủi ro sử dụng sai thuốc | Ảnh hưởng trực tiếp đến bước kiểm tra OTC/Rx và tư vấn dược sĩ |
| Management processes | Quản trị chất lượng dịch vụ và trải nghiệm khách hàng | Theo dõi chất lượng tư vấn, giao hàng, đổi trả và phản hồi khách hàng | Gắn với chỉ tiêu giao đúng, xử lý khiếu nại và chăm sóc sau bán |
| Core processes | Tiếp nhận nhu cầu mua thuốc đa kênh | Ghi nhận nhu cầu từ nhà thuốc, website, ứng dụng hoặc tổng đài | Là điểm bắt đầu của quy trình bán thuốc OTC O2O |
| Core processes | Phân loại OTC/Rx và kiểm tra điều kiện bán | Xác định đơn có thể xử lý online hay cần chuyển sang nhà thuốc | Là điểm quyết định nghiệp vụ quan trọng nhất của quy trình |
| Core processes | Tư vấn dược sĩ và xác nhận sản phẩm phù hợp | Hỗ trợ khách chọn đúng sản phẩm, cách dùng và lưu ý sử dụng | Tạo khác biệt giữa bán lẻ dược phẩm và bán lẻ thông thường |
| Core processes | Kiểm tra tồn kho và định tuyến đơn | Chọn nhà thuốc hoặc điểm xử lý phù hợp dựa trên tồn kho và vị trí khách hàng | Là nền tảng của mô hình O2O |
| Core processes | Thanh toán, soạn hàng và bàn giao | Xác nhận thanh toán, chuẩn bị thuốc, đóng gói và chuyển sang giao hàng hoặc nhận tại nhà thuốc | Tạo đầu ra vật lý của đơn hàng |
| Core processes | Giao hàng, click-and-collect và xác nhận hoàn tất | Đưa sản phẩm đến khách hoặc chuẩn bị cho khách nhận tại nhà thuốc | Là giai đoạn thực thi cam kết dịch vụ |
| Core processes | Đổi trả, khiếu nại và tư vấn sau bán | Xử lý phát sinh sau giao hàng, hoàn tiền, đổi sản phẩm hoặc hỗ trợ sử dụng | Là phần sau bán được chọn để phân tích trong đề tài |
| Support processes | Quản lý tồn kho, bổ sung hàng và hạn dùng | Bảo đảm thuốc có sẵn, đúng lô, đúng hạn sử dụng | Hỗ trợ kiểm tra tồn kho và hạn chế thiếu hàng khi xử lý đơn |
| Support processes | Quản lý nhà cung cấp và chất lượng hàng hóa | Bảo đảm nguồn cung, chứng từ, chất lượng sản phẩm | Hỗ trợ tính an toàn và khả năng truy xuất khi có đổi trả/khiếu nại |
| Support processes | Đào tạo dược sĩ và nhân viên vận hành | Chuẩn hóa tư vấn, bán hàng, đóng gói và xử lý khách hàng | Ảnh hưởng đến chất lượng tư vấn và xử lý ngoại lệ |
| Support processes | Vận hành hệ thống app, web, POS, CRM, OMS | Duy trì nền tảng tiếp nhận đơn, cập nhật trạng thái và lưu dữ liệu khách hàng | Là hạ tầng cho quy trình đa kênh và WFMS/BPMS |
| Support processes | Kế toán, đối soát thanh toán và hoàn tiền | Kiểm soát COD, ví điện tử, thẻ, chuyển khoản và hoàn tiền | Hỗ trợ bước thanh toán và xử lý đổi trả |
| Support processes | Pháp chế, bảo mật dữ liệu và xử lý sự cố | Kiểm soát rủi ro pháp lý, dữ liệu cá nhân và sự cố chất lượng | Hỗ trợ tuân thủ trong toàn bộ vòng đời đơn hàng |

### 6.2. Management processes

Management processes là nhóm quy trình định hướng và kiểm soát hoạt động của FPT Long Châu. Với một chuỗi nhà thuốc có quy mô lớn và tốc độ mở rộng nhanh, nhóm quy trình này có vai trò bảo đảm rằng hoạt động bán lẻ, kênh số, giao hàng và chăm sóc khách hàng phát triển theo cùng một định hướng.

Trước hết là quản trị chiến lược bán lẻ dược phẩm đa kênh. Long Châu không chỉ bán hàng tại nhà thuốc mà còn tiếp nhận nhu cầu qua website, ứng dụng và tổng đài. Vì vậy, cấp quản trị cần xác định mô hình phối hợp giữa kênh online và offline, trong đó nhà thuốc vật lý không chỉ là điểm bán mà còn là điểm tư vấn, điểm xử lý đơn và điểm nhận hàng.

Tiếp theo là quản trị danh mục sản phẩm và dịch vụ. Trong ngành dược, không phải sản phẩm nào cũng có thể xử lý giống nhau. Thuốc không kê đơn, thuốc kê đơn, thiết bị y tế, thực phẩm bảo vệ sức khỏe và dịch vụ tiêm chủng có điều kiện vận hành khác nhau. Đối với đề tài này, quản trị danh mục là tiền đề để phân biệt thuốc OTC có thể đặt trực tuyến với thuốc kê đơn cần kiểm tra điều kiện bán phù hợp.

Một nhóm quản trị quan trọng khác là quản trị tuân thủ dược và an toàn người dùng. Hoạt động bán thuốc có rủi ro cao hơn bán lẻ thông thường vì sản phẩm ảnh hưởng trực tiếp đến sức khỏe khách hàng. Do đó, các quy trình liên quan đến kiểm tra toa thuốc, tư vấn dược sĩ, hướng dẫn sử dụng, đổi trả và xử lý khiếu nại cần được đặt trong khung kiểm soát chặt chẽ.

Ngoài ra, quản trị chất lượng dịch vụ và trải nghiệm khách hàng giúp doanh nghiệp theo dõi các chỉ tiêu như thời gian xử lý đơn, tỷ lệ giao thành công, phản hồi khách hàng, chất lượng tư vấn và kết quả xử lý sau bán. Đây là nhóm quy trình có liên hệ trực tiếp với phần chăm sóc sau bán trong đề tài.

### 6.3. Core processes

Core processes là nhóm quy trình trực tiếp tạo giá trị cho khách hàng. Đối với FPT Long Châu, giá trị này không chỉ nằm ở việc bán được sản phẩm, mà còn nằm ở việc khách hàng được tư vấn đúng, nhận hàng thuận tiện, thanh toán linh hoạt và được hỗ trợ khi phát sinh vấn đề sau mua.

Trong phạm vi đề tài, chuỗi core process bắt đầu từ tiếp nhận nhu cầu mua thuốc. Khách hàng có thể phát sinh nhu cầu tại nhà thuốc, trên website, ứng dụng hoặc qua tổng đài. Với đơn hàng online, hệ thống cần ghi nhận thông tin khách hàng, sản phẩm, địa chỉ nhận hàng, hình thức thanh toán và nhu cầu tư vấn nếu có.

Sau bước tiếp nhận, quy trình cần phân loại đơn hàng. Đây là điểm khác biệt quan trọng của bán thuốc so với bán lẻ hàng tiêu dùng. Nếu sản phẩm thuộc nhóm thuốc kê đơn hoặc cần điều kiện xác minh, đơn hàng không nên được xử lý như một đơn OTC thông thường. Nếu sản phẩm là thuốc OTC và đủ điều kiện bán, quy trình có thể tiếp tục sang tư vấn, kiểm tra tồn kho và xác nhận đơn.

Bước tư vấn dược sĩ giữ vai trò chuyên môn trong quy trình. Dược sĩ có thể xác nhận sản phẩm phù hợp với nhu cầu, hướng dẫn cách dùng, cảnh báo lưu ý và hỗ trợ khách hàng điều chỉnh lựa chọn nếu cần. Ở Chương 7, bước này sẽ được tách thành một quy trình chi tiết để thể hiện rõ vai trò của dược sĩ trong luồng xử lý.

Sau khi sản phẩm phù hợp được xác nhận, quy trình chuyển sang kiểm tra tồn kho và định tuyến đơn. Với mô hình O2O, đơn online có thể được xử lý bởi nhà thuốc gần khách hàng hoặc điểm có đủ hàng. Nếu thiếu tồn kho, quy trình cần có nhánh ngoại lệ như đề xuất sản phẩm thay thế, chuyển điểm xử lý, hẹn thời gian khác hoặc thông báo không thể tiếp tục đơn hàng.

Các bước tiếp theo gồm xác nhận thanh toán, tạo đơn hàng, soạn hàng, kiểm tra thuốc, đóng gói và bàn giao. Tùy lựa chọn của khách, đơn có thể được giao tận nơi hoặc chuẩn bị để khách nhận tại nhà thuốc. Sau khi đơn hoàn tất, quy trình chưa kết thúc hoàn toàn vì vẫn có thể phát sinh yêu cầu đổi trả, hoàn tiền, khiếu nại giao hàng hoặc tư vấn sau bán.

### 6.4. Support processes

Support processes là nhóm quy trình không trực tiếp tạo ra giao dịch bán hàng với khách, nhưng bảo đảm core processes vận hành ổn định. Nếu thiếu nhóm quy trình này, hoạt động bán thuốc OTC đa kênh sẽ dễ gặp lỗi ở tồn kho, nhân sự, dữ liệu, thanh toán hoặc chất lượng dịch vụ.

Quản lý tồn kho, bổ sung hàng và hạn dùng là support process quan trọng nhất đối với quy trình O2O. Khi khách đặt hàng online, khả năng xử lý đơn phụ thuộc vào việc hệ thống có biết chính xác nhà thuốc nào còn hàng, số lượng bao nhiêu, hạn dùng còn phù hợp hay không. Nếu dữ liệu tồn kho không chính xác, quy trình có thể tạo đơn nhưng không thể giao đúng cam kết.

Quản lý nhà cung cấp, lô thuốc và chất lượng hàng hóa hỗ trợ khả năng truy xuất khi xảy ra đổi trả hoặc khiếu nại. Trong ngành dược, một phản ánh về chất lượng sản phẩm không chỉ là vấn đề dịch vụ khách hàng, mà còn có thể liên quan đến nhà cung cấp, lô hàng, điều kiện bảo quản và tuân thủ.

Đào tạo dược sĩ và nhân viên nhà thuốc cũng là quy trình hỗ trợ có ảnh hưởng trực tiếp đến trải nghiệm khách hàng. Dược sĩ cần nắm quy định phân loại sản phẩm, kỹ năng tư vấn và cách xử lý tình huống nhạy cảm. Nhân viên vận hành cần thực hiện đúng thao tác soạn hàng, đóng gói, bàn giao và cập nhật trạng thái.

Hạ tầng công nghệ gồm app, web, POS, CRM và hệ thống quản lý đơn hàng là nền tảng cho mô hình đa kênh. Các hệ thống này cần phối hợp để tiếp nhận đơn, lưu trạng thái, xác nhận thanh toán, chuyển thông tin cho nhà thuốc, cập nhật giao hàng và tạo ticket sau bán. Trong phần demo WFMS/BPMS, các trạng thái này có thể được mô phỏng bằng Trello hoặc Camunda.

### 6.5. Core process group được chọn

Core process group được chọn để phân tích sâu là: **bán thuốc OTC đa kênh gắn với giao hàng O2O và xử lý dịch vụ sau bán**.

Nhóm quy trình này được chọn vì có phạm vi đủ rõ, có điểm bắt đầu và điểm kết thúc tương đối xác định. Điểm bắt đầu là khi khách hàng phát sinh nhu cầu mua thuốc OTC qua app, website, tổng đài hoặc tại nhà thuốc. Điểm kết thúc là khi đơn hàng được giao/nhận thành công và các yêu cầu sau bán, nếu có, được xử lý.

Nhóm quy trình này cũng phù hợp với BPMN vì có nhiều tác nhân tham gia: khách hàng, hệ thống đặt hàng, dược sĩ, nhà thuốc, cổng thanh toán, đơn vị giao hàng và bộ phận chăm sóc khách hàng. Mỗi tác nhân có trách nhiệm riêng, tạo điều kiện để chia pool, lane, activity, gateway và data object rõ ràng.

Ngoài ra, quy trình có nhiều quyết định nghiệp vụ phù hợp để mô tả bằng DMN. Ví dụ: đơn có phải thuốc OTC hay không, có cần toa thuốc hay không, có cần dược sĩ tư vấn hay không, tồn kho có đủ hay không, khách chọn giao hàng hay nhận tại nhà thuốc, thanh toán đã hoàn tất hay chưa, yêu cầu sau bán có đủ điều kiện đổi trả hay không.

Các quy trình chi tiết dự kiến đưa sang Chương 7 gồm: tiếp nhận nhu cầu mua thuốc OTC đa kênh, kiểm tra và phân loại OTC/Rx, tư vấn dược sĩ, kiểm tra tồn kho và chọn điểm xử lý, xác nhận thanh toán, soạn hàng và kiểm tra thuốc, bàn giao giao hàng hoặc chuẩn bị nhận tại nhà thuốc, hoàn tất giao hàng/click-and-collect, và xử lý đổi trả, khiếu nại hoặc tư vấn sau bán.

### 6.6. Hạn chế khi dựng landscape từ dữ liệu công khai

Landscape trong chương này được xây dựng từ dữ liệu công khai nên có một số hạn chế. Thứ nhất, báo cáo thường niên và website chính sách chỉ cung cấp thông tin ở mức tổng quan, không mô tả đầy đủ quy trình nội bộ, vai trò nhân sự, hệ thống quản trị đơn hàng hoặc các chỉ số SLA thực tế.

Thứ hai, các bước trong quy trình như định tuyến đơn, kiểm tra tồn kho, phân công dược sĩ, xử lý giao thất bại và tạo ticket CSKH được suy luận dựa trên logic vận hành của bán lẻ dược phẩm đa kênh. Vì vậy, đây là mô hình học thuật phục vụ phân tích BPM, không phải sơ đồ vận hành chính thức của FPT Long Châu.

Thứ ba, một số thông tin công khai có thể khác nhau theo thời điểm. Ví dụ, số lượng nhà thuốc, trung tâm tiêm chủng hoặc chính sách giao hàng có thể thay đổi sau thời điểm tài liệu được thu thập. Khi đưa vào báo cáo cuối cùng, cần ghi rõ mốc thời gian truy cập và ưu tiên số liệu từ báo cáo thường niên khi nói về kết quả năm 2024.

Thứ tư, dữ liệu công khai không cho biết đầy đủ các quy định nội bộ về kiểm soát rủi ro dược, bảo mật dữ liệu khách hàng, tích hợp hệ thống, xử lý hoàn tiền và kiểm tra chất lượng sau bán. Do đó, các BPMN và DMN ở chương sau cần được trình bày như mô hình đề xuất hoặc mô hình suy luận hợp lý, tránh khẳng định là quy trình nội bộ chính thức của doanh nghiệp.

## Tài Liệu Tham Khảo Cho Chương 6

[1] FPT Retail Investor Relations: https://frt.vn/en/investor-relations

[2] FPT Retail Annual Report 2024: https://file.fpts.com.vn/FileStore2/File/2025/03/27/20250327_FRT_250327_Annual_Report_2024.pdf

[3] Chính sách giao hàng Long Châu, truy cập ngày 09/05/2026: https://nhathuoclongchau.com.vn/chinh-sach/chinh-sach-giao-hang

[4] Chính sách thanh toán Long Châu, truy cập ngày 09/05/2026: https://nhathuoclongchau.com.vn/chinh-sach/chinh-sach-thanh-toan

[5] Chính sách đổi trả Long Châu, truy cập ngày 09/05/2026: https://nhathuoclongchau.com.vn/chinh-sach/chinh-sach-doi-tra

