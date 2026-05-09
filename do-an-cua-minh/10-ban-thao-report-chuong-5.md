# Bản Thảo Report - Chương 5

Đề tài: **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

Ghi chú: Đây là bản thảo nội dung, chưa phải bản `.docx` cuối cùng. Chương này cung cấp cơ sở lý thuyết để triển khai Chương 6 và Chương 7.

## Chương 5: Cơ Sở Lý Thuyết Và Nghiên Cứu Liên Quan

### 5.1. Business Process Management

Business Process Management, viết tắt là BPM, là cách tiếp cận quản trị tập trung vào việc nhận diện, mô tả, phân tích, cải tiến và theo dõi các quy trình nghiệp vụ trong doanh nghiệp. Thay vì chỉ nhìn doanh nghiệp theo từng phòng ban riêng lẻ, BPM xem hoạt động kinh doanh như một chuỗi công việc có đầu vào, đầu ra, tác nhân tham gia, dữ liệu xử lý và kết quả cần đạt được. [7][8][9]

Trong đề tài này, BPM được sử dụng để phân tích quy trình bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu. Quy trình này không chỉ gồm bước khách hàng đặt hàng và nhận hàng, mà còn liên quan đến phân loại sản phẩm OTC/Rx, tư vấn dược sĩ, kiểm tra tồn kho, xác nhận thanh toán, soạn hàng, giao hàng hoặc nhận tại nhà thuốc, và xử lý các phát sinh sau bán.

Vòng đời BPM có nhiều biến thể trong các tài liệu khác nhau, nhưng thường xoay quanh các giai đoạn chính: nhận diện quy trình, khám phá quy trình hiện tại, phân tích vấn đề, thiết kế lại quy trình, triển khai và giám sát. Trong phạm vi môn học, đề tài tập trung vào các bước nhận diện, mô hình hóa và đề xuất cải tiến. Do nhóm không có quyền truy cập hệ thống nội bộ của Long Châu, nội dung phân tích được xây dựng dựa trên tài liệu công khai, logic nghiệp vụ bán lẻ dược phẩm và các giả định hợp lý. [10]

Đối với bán thuốc OTC theo mô hình O2O, BPM có ý nghĩa vì quy trình có nhiều điểm chuyển giao giữa khách hàng, hệ thống đặt hàng, nhà thuốc, dược sĩ, cổng thanh toán, giao vận và chăm sóc khách hàng. Nếu các bước này không được mô tả rõ, doanh nghiệp có thể gặp rủi ro như xử lý sai loại thuốc, giao hàng chậm, thiếu tồn kho, cập nhật trạng thái không nhất quán hoặc phản hồi sau bán không kịp thời.

### 5.2. Business Process Landscape

Business process landscape là bức tranh tổng quan về các nhóm quy trình chính trong doanh nghiệp. Công cụ này giúp người phân tích không đi ngay vào một quy trình nhỏ, mà trước hết xác định doanh nghiệp đang vận hành những nhóm hoạt động nào và nhóm nào trực tiếp tạo giá trị cho khách hàng. Các khung phân loại quy trình như APQC Process Classification Framework cũng cho thấy giá trị của việc nhìn doanh nghiệp ở cấp kiến trúc quy trình trước khi đi vào từng quy trình chi tiết. [11]

Thông thường, business process landscape được chia thành ba nhóm: management processes, core processes và support processes. Management processes là các quy trình định hướng và kiểm soát, chẳng hạn quản trị chiến lược, quản trị chất lượng dịch vụ, quản trị tuân thủ và quản trị rủi ro. Core processes là các quy trình trực tiếp tạo giá trị cho khách hàng, như tư vấn, bán thuốc, xử lý đơn hàng, giao hàng và chăm sóc sau bán. Support processes là các quy trình hỗ trợ vận hành, như quản lý tồn kho, đào tạo nhân sự, vận hành hệ thống công nghệ, kế toán và đối soát thanh toán.

Đối với FPT Long Châu, business process landscape giúp đặt quy trình bán thuốc OTC đa kênh vào đúng vị trí trong toàn bộ hoạt động doanh nghiệp. Long Châu không chỉ vận hành nhà thuốc vật lý, mà còn kết hợp website, ứng dụng, tổng đài, giao hàng và dịch vụ chăm sóc sau bán. Vì vậy, việc xây dựng landscape giúp nhóm nhìn rõ mối liên hệ giữa quy trình bán hàng, tư vấn dược, quản lý tồn kho, thanh toán, giao vận và CSKH.

Từ landscape này, đề tài chọn core process group là bán thuốc OTC đa kênh gắn với giao hàng O2O và xử lý sau bán. Đây là nhóm quy trình có phạm vi đủ rõ để mô hình hóa, có nhiều tác nhân để chia lane BPMN, có nhiều điều kiện để biểu diễn bằng DMN và có thể mô phỏng bằng WFMS/BPMS.

### 5.3. BPMN 2.0

Business Process Model and Notation 2.0, viết tắt là BPMN 2.0, là chuẩn ký pháp dùng để mô hình hóa quy trình nghiệp vụ. BPMN giúp chuyển mô tả quy trình từ dạng văn bản sang sơ đồ trực quan, qua đó hỗ trợ cả người nghiệp vụ và người kỹ thuật cùng hiểu một luồng xử lý. [12][13]

Một số thành phần cơ bản của BPMN gồm event, activity, gateway, sequence flow, pool, lane, data object và text annotation. Event thể hiện điểm bắt đầu, kết thúc hoặc sự kiện phát sinh trong quy trình. Activity thể hiện công việc cần thực hiện. Gateway thể hiện điểm rẽ nhánh hoặc hợp nhất luồng xử lý. Pool và lane giúp phân biệt các bên tham gia, ví dụ khách hàng, hệ thống đặt hàng, dược sĩ, nhà thuốc, cổng thanh toán, đơn vị giao hàng và CSKH.

Trong đề tài Long Châu, BPMN phù hợp để mô hình hóa các quy trình như tiếp nhận nhu cầu mua thuốc OTC, kiểm tra và phân loại OTC/Rx, tư vấn dược sĩ, kiểm tra tồn kho, xác nhận thanh toán, soạn hàng, giao hàng, nhận tại nhà thuốc và xử lý yêu cầu sau bán. Các data object có thể gồm giỏ hàng, thông tin khách hàng, ảnh toa thuốc nếu có, đơn hàng, biên nhận thanh toán, mã vận đơn, phiếu đổi trả hoặc ticket khiếu nại.

Ưu điểm của BPMN trong đề tài là khả năng thể hiện rõ trách nhiệm giữa các tác nhân và các điểm ngoại lệ. Ví dụ, nếu sản phẩm thuộc nhóm cần toa, quy trình phải chuyển sang hướng xử lý khác thay vì tiếp tục bán trực tuyến như đơn OTC thông thường. Nếu thiếu tồn kho tại nhà thuốc gần khách hàng, hệ thống có thể cần điều hướng sang điểm xử lý khác hoặc thông báo cho khách hàng. Những tình huống này nếu chỉ mô tả bằng văn bản sẽ khó kiểm soát, nhưng khi đưa vào BPMN sẽ dễ nhận diện hơn.

### 5.4. Decision Model and Notation

Decision Model and Notation, viết tắt là DMN, là chuẩn dùng để mô hình hóa các quyết định nghiệp vụ. Nếu BPMN tập trung vào luồng công việc, thì DMN tập trung vào logic quyết định bên trong quy trình. Hai công cụ này có thể bổ sung cho nhau: BPMN mô tả “làm gì trước, làm gì sau”, còn DMN mô tả “dựa vào điều kiện nào để chọn hướng xử lý”. [14][15]

Trong quy trình bán thuốc OTC đa kênh, nhiều quyết định có tính lặp lại và cần được chuẩn hóa. Ví dụ: đơn hàng có sản phẩm kê đơn hay không, khách hàng có cung cấp toa thuốc hay không, sản phẩm có cần dược sĩ tư vấn hay không, tồn kho tại nhà thuốc gần nhất có đủ hay không, phương thức nhận hàng là giao tận nơi hay nhận tại nhà thuốc, và thanh toán đã hoàn tất hay chưa.

Việc đưa các quyết định này vào bảng DMN giúp tách logic nghiệp vụ ra khỏi sơ đồ quy trình. Thay vì vẽ quá nhiều nhánh gateway trong BPMN, nhóm có thể dùng một business rule task để gọi bảng quyết định. Kết quả của bảng DMN có thể là “cho phép xử lý như đơn OTC”, “chuyển sang tư vấn dược sĩ”, “yêu cầu khách đến nhà thuốc”, “chuyển sang trạng thái thiếu tồn kho” hoặc “tạo ticket CSKH”.

Đối với đề tài, DMN đặc biệt phù hợp với quyết định phân loại đơn hàng. Bảng quyết định có thể sử dụng các biến đầu vào như loại sản phẩm, yêu cầu toa thuốc, tình trạng tồn kho, nhu cầu tư vấn và hình thức nhận hàng. Cách làm này giúp quy trình minh bạch hơn, dễ kiểm tra hơn và dễ điều chỉnh hơn khi chính sách nghiệp vụ thay đổi.

### 5.5. WFMS/BPMS và Automation

Workflow Management System, viết tắt là WFMS, là hệ thống hỗ trợ quản lý luồng công việc, trạng thái xử lý, phân công người phụ trách và theo dõi tiến độ. Business Process Management System, viết tắt là BPMS, có phạm vi rộng hơn, thường hỗ trợ mô hình hóa, thực thi, giám sát và tối ưu hóa quy trình nghiệp vụ. Vì vậy, trong báo cáo này, Trello và Base.vn được xem là công cụ phù hợp để minh họa quản lý workflow/trạng thái công việc, còn Camunda được xem là hướng BPMS phù hợp hơn với BPMN/DMN.

Trong phạm vi đề tài, Trello có thể được sử dụng như một WFMS đơn giản để mô phỏng quy trình xử lý đơn thuốc OTC O2O. Mỗi thẻ đại diện cho một đơn hàng hoặc yêu cầu sau bán. Các cột thể hiện trạng thái như mới tiếp nhận, chờ kiểm tra toa, chờ tư vấn dược sĩ, chờ kiểm tra tồn kho, chờ thanh toán, đang soạn hàng, đang giao hàng hoặc chờ nhận tại nhà thuốc, hoàn tất và ngoại lệ/khiếu nại. Trello cũng hỗ trợ các rule tự động thông qua tính năng Automation/Butler. [16][17]

Automation trong WFMS có thể giúp giảm thao tác thủ công và bảo đảm trạng thái được cập nhật nhất quán. Ví dụ, đơn có nhãn “cần tư vấn” có thể tự động được gán cho dược sĩ; đơn thiếu tồn kho có thể được chuyển sang cột ngoại lệ; đơn đã thanh toán có thể chuyển sang bước soạn hàng; đơn giao thất bại có thể tạo checklist liên hệ lại khách hàng hoặc ticket CSKH.

Camunda có thể được xem như hướng BPMS nâng cao hơn vì hỗ trợ mô hình BPMN và DMN ở mức thực thi. Với Camunda, quy trình order-to-delivery có thể được biểu diễn bằng BPMN, trong đó các quyết định như phân loại đơn OTC/Rx hoặc chọn hướng xử lý tồn kho được biểu diễn bằng DMN. Trong phạm vi môn học, nếu chưa triển khai đầy đủ hệ thống, nhóm vẫn có thể dùng Camunda như minh họa cho khả năng tự động hóa quy trình ở mức chuyên nghiệp hơn. [18][19][20]

Đối với Long Châu, automation không nên được hiểu là thay thế hoàn toàn vai trò con người. Trong lĩnh vực dược phẩm, dược sĩ vẫn giữ vai trò quan trọng ở các bước cần tư vấn, xác nhận thông tin và xử lý tình huống nhạy cảm. Automation phù hợp hơn với các tác vụ có tính lặp lại như phân loại ban đầu, cập nhật trạng thái, nhắc việc, định tuyến ngoại lệ và tạo ticket sau bán.

### 5.6. Doanh nghiệp và quy trình tương tự

Để kiểm tra tính hợp lý của quy trình đề xuất, đề tài tham khảo các mô hình tương tự trong bán lẻ đa kênh, giao hàng và chăm sóc sau bán. Các doanh nghiệp bán lẻ hiện đại thường không chỉ xử lý đơn hàng tại cửa hàng, mà còn kết nối website, ứng dụng, tổng đài, điểm bán vật lý, kho hàng, đối tác giao vận và bộ phận CSKH.

Trong bán lẻ đa kênh, một quy trình phổ biến gồm tiếp nhận đơn hàng, xác minh thông tin khách, kiểm tra tồn kho, xác nhận thanh toán, soạn hàng, bàn giao giao vận, cập nhật trạng thái và xử lý yêu cầu sau bán. Với mô hình O2O, điểm đáng chú ý là đơn hàng có thể bắt đầu trên kênh trực tuyến nhưng được xử lý bởi điểm bán ngoại tuyến gần khách hàng. Điều này làm cho quy trình cần có cơ chế định tuyến đơn hàng, kiểm soát tồn kho và cập nhật trạng thái theo thời gian gần thực.

Tuy nhiên, quy trình bán thuốc OTC có đặc điểm khác với bán lẻ thông thường. Sản phẩm dược liên quan đến sức khỏe người dùng, vì vậy cần phân biệt rõ thuốc không kê đơn và thuốc kê đơn, cần tư vấn dược sĩ trong một số trường hợp, cần hướng dẫn sử dụng phù hợp và cần kiểm soát điều kiện đổi trả. Do đó, khi benchmark các quy trình bán lẻ hoặc giao hàng, đề tài chỉ tham khảo cấu trúc xử lý chung, không sao chép trực tiếp quy trình của ngành khác.

Các quy trình tương tự trong giao hàng cũng cung cấp cơ sở để mô hình hóa trạng thái và ngoại lệ. Một đơn hàng có thể giao thành công, giao thất bại, khách hẹn lại, sai thông tin liên hệ, thiếu hàng hoặc phát sinh yêu cầu hoàn/đổi. Những tình huống này cần được đưa vào BPMN và WFMS để quy trình không chỉ mô tả luồng lý tưởng, mà còn phản ánh các trường hợp thực tế thường gặp.

Từ các nghiên cứu và mô hình tương tự, có thể rút ra rằng quy trình bán thuốc OTC O2O cần kết hợp ba lớp: lớp nghiệp vụ dược, lớp vận hành bán lẻ và lớp công nghệ quản lý quy trình. BPM giúp xác định và cải tiến quy trình, BPMN giúp mô hình hóa luồng công việc, DMN giúp chuẩn hóa quyết định nghiệp vụ, còn WFMS/BPMS giúp mô phỏng và tự động hóa một phần hoạt động xử lý đơn hàng.

## Tài Liệu Tham Khảo Cho Chương 5

[7] Dumas, M., La Rosa, M., Mendling, J., & Reijers, H. A. *Fundamentals of Business Process Management*. Springer.

[8] Weske, M. *Business Process Management: Concepts, Languages, Architectures*. Springer.

[9] IBM. *What is business process management?*: https://www.ibm.com/think/topics/business-process-management

[10] SAP Signavio. *Business Process Management Lifecycle*: https://www.signavio.com/wiki/bpm/business-process-management-lifecycle/

[11] APQC. *Process Frameworks*: https://www.apqc.org/process-frameworks

[12] Object Management Group. *BPMN*: https://www.omg.org/bpmn/

[13] Object Management Group. *Business Process Model and Notation, Version 2.0.2*: https://www.omg.org/spec/BPMN/2.0.2/

[14] Object Management Group. *Decision Model and Notation*: https://www.omg.org/dmn/

[15] Object Management Group. *DMN Specification*: https://www.omg.org/spec/DMN/

[16] Atlassian. *Creating a new Trello board*: https://support.atlassian.com/trello/docs/creating-a-new-board/

[17] Trello. *Butler Automation*: https://trello.com/butler-automation

[18] Camunda Docs. *Concepts overview*: https://docs.camunda.io/docs/components/concepts/concepts-overview/

[19] Camunda Docs. *BPMN*: https://docs.camunda.io/docs/components/modeler/bpmn/

[20] Camunda Docs. *DMN*: https://docs.camunda.io/docs/components/modeler/dmn/
