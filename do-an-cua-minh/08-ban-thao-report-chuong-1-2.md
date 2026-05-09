# Bản Thảo Report - Chương 1 Và Chương 2

Đề tài: **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

Ghi chú: Đây là bản thảo nội dung, chưa phải bản `.docx` cuối cùng. Khi chuyển sang Word cần chuẩn hóa lại định dạng, đánh số hình/bảng và trích dẫn.

## Chương 1: Tổng Quan Về Doanh Nghiệp

### 1.1. Giới thiệu FPT Retail và FPT Long Châu

FPT Retail là doanh nghiệp bán lẻ thuộc hệ sinh thái FPT, hoạt động trong lĩnh vực bán lẻ kỹ thuật số và chăm sóc sức khỏe. Doanh nghiệp hiện vận hành hai mảng kinh doanh nổi bật là FPT Shop và FPT Long Châu. Trong đó, FPT Long Châu là chuỗi nhà thuốc và dịch vụ sức khỏe, tập trung vào bán lẻ dược phẩm, sản phẩm chăm sóc sức khỏe và phát triển hệ thống trung tâm tiêm chủng. [1][2]

Trong cơ cấu hoạt động của FPT Retail, Long Châu đang giữ vai trò ngày càng quan trọng. Nếu FPT Shop đại diện cho mảng bán lẻ thiết bị công nghệ, thì Long Châu là trụ cột tăng trưởng trong lĩnh vực dược phẩm và chăm sóc sức khỏe. Sự mở rộng của Long Châu cho thấy định hướng phát triển mô hình bán lẻ hiện đại, kết hợp giữa mạng lưới cửa hàng vật lý, nền tảng số và dịch vụ khách hàng sau bán. [2]

### 1.2. Quy mô và kết quả hoạt động

Theo Báo cáo thường niên FPT Retail năm 2024, FPT Long Châu đạt doanh thu 25.320 tỷ đồng trong năm 2024, tăng khoảng 59% so với năm 2023. Mảng Long Châu đóng góp 63% vào doanh thu hợp nhất của FPT Retail, cho thấy đây là một trong những mảng kinh doanh trọng yếu của toàn hệ thống. [2]

Về quy mô mạng lưới, đến cuối năm 2024, FPT Long Châu có 1.943 nhà thuốc và 126 trung tâm tiêm chủng. So với cuối năm 2023, hệ thống tăng thêm 446 nhà thuốc và 116 trung tâm tiêm chủng. Quy mô này phản ánh tốc độ mở rộng nhanh, đồng thời đặt ra yêu cầu cao về chuẩn hóa quy trình vận hành, quản lý tồn kho, tư vấn dược, giao hàng và chăm sóc khách hàng sau bán. [2]

Từ góc độ phân tích quy trình nghiệp vụ, Long Châu là một trường hợp đáng chú ý vì doanh nghiệp không chỉ bán sản phẩm như một chuỗi bán lẻ thông thường. Hoạt động tại Long Châu còn gắn với tư vấn dược, kiểm soát loại sản phẩm, điều kiện bán thuốc, thông tin khách hàng, giao hàng đa kênh và xử lý sau bán. Các yếu tố này làm cho quy trình vận hành có nhiều điểm quyết định, nhiều bộ phận tham gia và nhiều tình huống ngoại lệ cần được mô hình hóa rõ.

### 1.3. Mô hình kinh doanh và kênh phục vụ

FPT Long Châu vận hành theo mô hình bán lẻ đa kênh, kết hợp giữa nhà thuốc vật lý, website, ứng dụng và tổng đài. Khách hàng có thể mua sản phẩm trực tiếp tại nhà thuốc hoặc đặt hàng qua các kênh số đối với nhóm sản phẩm phù hợp. Theo chính sách giao hàng công khai của Long Châu, thuốc không kê đơn có thể được đặt qua website, ứng dụng hoặc tổng đài, trong khi thuốc kê đơn chỉ được bán tại nhà thuốc khi có đơn thuốc hợp lệ và không bán trực tuyến. [3]

Mô hình phục vụ này mang tính O2O, tức là kết nối giữa kênh trực tuyến và điểm bán ngoại tuyến. Một đơn hàng có thể bắt đầu từ nhu cầu của khách hàng trên app, website hoặc tổng đài, sau đó được xử lý bởi hệ thống đặt hàng, nhà thuốc, dược sĩ, đơn vị giao hàng hoặc điểm nhận tại nhà thuốc. Khách hàng có thể theo dõi trạng thái đơn hàng qua ứng dụng hoặc liên hệ tổng đài khi cần hỗ trợ. [3]

Về thanh toán, Long Châu hỗ trợ nhiều phương thức như thanh toán khi nhận hàng, ví điện tử, thẻ ngân hàng và chuyển khoản bằng mã QR cho từng giao dịch. Sự đa dạng phương thức thanh toán giúp tăng tính thuận tiện cho khách hàng, nhưng đồng thời cũng làm quy trình xử lý đơn hàng có thêm các bước kiểm tra, xác nhận và đối soát. [4]

Ngoài bán lẻ dược phẩm, Long Châu còn phát triển dịch vụ tiêm chủng. Website tiêm chủng Long Châu cung cấp thông tin về hệ thống trung tâm, tổng đài tư vấn đặt hẹn, sổ tiêm chủng điện tử và nhắc lịch tiêm. Đây là nhóm dịch vụ có thể mở rộng thêm trong phân tích quy trình, đặc biệt ở các bước đặt lịch, tiếp nhận khách hàng, theo dõi sau tiêm và quản lý hồ sơ dịch vụ. [6]

### 1.4. Giá trị nghiệp vụ cần phân tích

FPT Long Châu phù hợp để phân tích quy trình nghiệp vụ vì doanh nghiệp có quy mô lớn, tốc độ mở rộng nhanh và hoạt động trong lĩnh vực có yêu cầu chuyên môn. Khi mạng lưới nhà thuốc và trung tâm dịch vụ mở rộng, quy trình vận hành cần được chuẩn hóa để bảo đảm chất lượng phục vụ đồng đều giữa các điểm bán. [2]

Đề tài tập trung vào quy trình bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán. Đây là nhóm quy trình có đầu vào, đầu ra và các tác nhân tương đối rõ: khách hàng, hệ thống đặt hàng, dược sĩ, nhà thuốc, bộ phận giao hàng và chăm sóc khách hàng. Quy trình cũng có nhiều điểm quyết định như phân loại đơn OTC/Rx, kiểm tra tồn kho, xác nhận thanh toán, lựa chọn hình thức nhận hàng và xử lý trường hợp giao hàng không thành công. [3][4][5]

Việc phân tích nhóm quy trình này giúp làm rõ cách một chuỗi bán lẻ dược phẩm tổ chức hoạt động từ lúc tiếp nhận nhu cầu đến khi hoàn tất giao hàng và hỗ trợ sau bán. Đồng thời, đây cũng là nền tảng để đề xuất mô hình hóa bằng BPMN, xây dựng bảng quyết định bằng DMN và mô phỏng quản lý trạng thái xử lý bằng WFMS/BPMS.

## Chương 2: Lý Do Chọn Đề Tài

### 2.1. Nhu cầu thực tiễn

Khách hàng ngày càng quen với việc mua sắm qua kênh số, trong đó có các sản phẩm chăm sóc sức khỏe và thuốc không kê đơn. Tuy nhiên, bán thuốc và sản phẩm dược không giống với bán lẻ thông thường. Một số sản phẩm cần được phân biệt giữa thuốc kê đơn và không kê đơn, một số tình huống cần tư vấn dược sĩ, và một số trường hợp cần hướng dẫn khách hàng đến nhà thuốc hoặc cơ sở y tế phù hợp. [3]

Đối với khách hàng, giá trị của dịch vụ không chỉ nằm ở việc mua được sản phẩm. Khách hàng còn cần đơn hàng được xử lý nhanh, sản phẩm chính xác, hướng dẫn sử dụng phù hợp và có kênh hỗ trợ khi phát sinh vấn đề. Vì vậy, quy trình bán thuốc đa kênh cần kết nối tốt giữa hệ thống đặt hàng, nhà thuốc, dược sĩ, thanh toán, giao hàng và chăm sóc khách hàng sau bán.

Đối với doanh nghiệp, mô hình O2O giúp mở rộng khả năng phục vụ khách hàng nhưng cũng tạo ra nhiều điểm chuyển giao trong quy trình. Mỗi điểm chuyển giao đều có khả năng phát sinh lỗi, chẳng hạn thiếu hàng, thanh toán chưa hoàn tất, giao hàng không thành công, khách hàng đổi ý hoặc yêu cầu đổi trả. Các tình huống này cần được mô tả rõ để doanh nghiệp có thể kiểm soát chất lượng vận hành. [3][5]

### 2.2. Minh chứng từ số liệu và chính sách công khai

Số liệu năm 2024 cho thấy Long Châu đã trở thành mảng kinh doanh lớn của FPT Retail, với doanh thu 25.320 tỷ đồng và đóng góp 63% vào doanh thu hợp nhất. Quy mô này cho thấy việc chuẩn hóa quy trình không chỉ là yêu cầu nội bộ, mà còn là điều kiện để duy trì chất lượng dịch vụ khi hệ thống tiếp tục mở rộng. [2]

Đến cuối năm 2024, Long Châu có 1.943 nhà thuốc và 126 trung tâm tiêm chủng. Với mạng lưới lớn như vậy, nếu quy trình xử lý đơn hàng, tư vấn, giao hàng và sau bán không được mô hình hóa rõ, việc phối hợp giữa các bộ phận có thể gặp khó khăn. Ngược lại, nếu quy trình được mô tả bằng các công cụ như BPMN và DMN, nhóm phân tích có thể xác định rõ vai trò, điểm quyết định, trạng thái đơn hàng và các ngoại lệ cần xử lý. [2]

Các chính sách công khai của Long Châu về giao hàng, thanh toán và đổi trả cũng cho thấy quy trình nghiệp vụ có nhiều trạng thái và điều kiện xử lý. Ví dụ, đơn hàng có thể thanh toán bằng COD, ví điện tử, thẻ ngân hàng hoặc chuyển khoản QR; trường hợp giao hàng lần đầu không thành công cần liên hệ khách hàng để sắp xếp lại lịch giao; sản phẩm lỗi hoặc không lỗi có các điều kiện đổi trả khác nhau. [3][4][5]

Những dữ liệu này tạo cơ sở thực tế để nhóm lựa chọn đề tài. Đề tài không chỉ dựa trên mô tả lý thuyết về quản trị quy trình, mà còn có nguồn công khai đủ để phân tích một quy trình gần với hoạt động thực tế của doanh nghiệp.

### 2.3. Lý do lựa chọn của nhóm

Nhóm lựa chọn đề tài **"Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu"** vì đề tài kết hợp được ba yếu tố: bán lẻ, công nghệ và dịch vụ sức khỏe. Đây là bối cảnh phù hợp với môn học về phân tích và thiết kế quy trình nghiệp vụ, vì quy trình có nhiều tác nhân, nhiều điểm quyết định và nhiều trường hợp ngoại lệ.

Về mặt học thuật, đề tài cho phép nhóm vận dụng các công cụ như business process landscape, BPMN, DMN và WFMS/BPMS. Nhóm có thể bắt đầu từ bức tranh tổng quan của doanh nghiệp, sau đó chọn một nhóm core process để phân tích sâu, mô hình hóa luồng công việc và đề xuất một số điểm có thể tự động hóa.

Về mặt thực tiễn, quy trình bán thuốc OTC đa kênh có thể được mô phỏng bằng một hệ thống quản lý trạng thái đơn hàng, chẳng hạn như Trello hoặc một BPMS như Camunda. Các bước như phân loại đơn, kiểm tra tồn kho, xác nhận thanh toán, giao hàng, xử lý giao thất bại và tiếp nhận yêu cầu đổi trả đều có thể được chuyển thành trạng thái, điều kiện và hành động cụ thể.

Từ các lý do trên, đề tài có tính khả thi trong phạm vi môn học, có nguồn dữ liệu công khai để tham khảo và có khả năng mở rộng thành giải pháp quản lý quy trình cho chuỗi nhà thuốc hoặc chuỗi bán lẻ chăm sóc sức khỏe.

## Tài Liệu Tham Khảo Cho Chương 1-2

[1] FPT Retail Investor Relations: https://frt.vn/en/investor-relations

[2] FPT Retail Annual Report 2024: https://file.fpts.com.vn/FileStore2/File/2025/03/27/20250327_FRT_250327_Annual_Report_2024.pdf

[3] Chính sách giao hàng Long Châu, truy cập ngày 09/05/2026: https://nhathuoclongchau.com.vn/chinh-sach/chinh-sach-giao-hang

[4] Chính sách thanh toán Long Châu, truy cập ngày 09/05/2026: https://nhathuoclongchau.com.vn/chinh-sach/chinh-sach-thanh-toan

[5] Chính sách đổi trả Long Châu, truy cập ngày 09/05/2026: https://nhathuoclongchau.com.vn/chinh-sach/chinh-sach-doi-tra

[6] Hệ thống trung tâm tiêm chủng Long Châu, truy cập ngày 09/05/2026: https://tiemchunglongchau.com.vn/he-thong-trung-tam

## Ghi Chú Cần Kiểm Tra Trước Khi Đưa Vào Bản Nộp

- Số trung tâm tiêm chủng cuối năm 2024 là 126 theo Báo cáo thường niên FPT Retail 2024.
- Số trung tâm tiêm chủng đang hiển thị trên website tại ngày 09/05/2026 có thể khác số cuối năm 2024. Không trộn hai mốc thời gian này trong cùng một câu.
- Số nhân sự Long Châu khoảng 17.700 người chưa đưa vào bản thảo này vì cần mở đúng trang trong PDF để đối chiếu lại trước khi dùng.

