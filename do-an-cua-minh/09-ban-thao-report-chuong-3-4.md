# Bản Thảo Report - Chương 3 Và Chương 4

Đề tài: **Phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu**

Ghi chú: Đây là bản thảo nội dung, chưa phải bản `.docx` cuối cùng. Nội dung được viết để nối tiếp [Chương 1-2](./08-ban-thao-report-chuong-1-2.md).

## Chương 3: Mục Tiêu Đề Tài

### 3.1. Mục tiêu tổng quát

Mục tiêu tổng quát của đề tài là phân tích và thiết kế quy trình nghiệp vụ bán thuốc OTC đa kênh, giao hàng O2O và xử lý dịch vụ sau bán tại FPT Long Châu. Trọng tâm của đề tài là làm rõ cách một nhu cầu mua thuốc không kê đơn được tiếp nhận từ các kênh như website, ứng dụng hoặc tổng đài, sau đó được phân loại, tư vấn, kiểm tra tồn kho, xác nhận thanh toán, soạn hàng, giao hàng hoặc chuẩn bị nhận tại nhà thuốc, và cuối cùng là xử lý các yêu cầu phát sinh sau bán.

Thông qua việc phân tích quy trình này, đề tài hướng đến việc mô hình hóa hoạt động nghiệp vụ bằng các công cụ quản trị quy trình như business process landscape, BPMN, DMN và WFMS/BPMS. Kết quả nghiên cứu không nhằm thay thế hệ thống vận hành thực tế của Long Châu, mà nhằm xây dựng một mô hình học thuật có tính khả thi, thể hiện rõ vai trò của các tác nhân, dữ liệu đầu vào - đầu ra, điểm quyết định và các ngoại lệ thường gặp trong quy trình bán thuốc OTC theo mô hình đa kênh.

Phạm vi nghiên cứu được giới hạn ở nhóm quy trình bán thuốc OTC, giao hàng O2O và chăm sóc sau bán. Các dịch vụ khác của Long Châu, chẳng hạn như tiêm chủng, chỉ được xem như bối cảnh mở rộng của hệ sinh thái chăm sóc sức khỏe và không phải trọng tâm phân tích trong đề tài này.

### 3.2. Mục tiêu cụ thể

Thứ nhất, đề tài tìm hiểu tổng quan về FPT Retail và FPT Long Châu, bao gồm mô hình kinh doanh, quy mô hoạt động, các kênh phục vụ khách hàng và vai trò của Long Châu trong hệ thống bán lẻ dược phẩm hiện đại. Nội dung này giúp xác định bối cảnh thực tế của quy trình cần phân tích.

Thứ hai, đề tài xây dựng business process landscape cho FPT Long Châu, phân chia các nhóm quy trình thành management processes, core processes và support processes. Trên cơ sở đó, nhóm lựa chọn core process group là bán thuốc OTC đa kênh gắn với giao hàng O2O và xử lý sau bán để phân tích sâu.

Thứ ba, đề tài đặc tả các quy trình nghiệp vụ chính trong luồng xử lý đơn hàng OTC, bao gồm tiếp nhận nhu cầu mua thuốc, kiểm tra và phân loại đơn OTC/Rx, tư vấn dược sĩ, kiểm tra tồn kho và chọn điểm xử lý đơn, xác nhận thanh toán, soạn hàng và kiểm tra thuốc, bàn giao giao hàng hoặc chuẩn bị nhận tại nhà thuốc, hoàn tất đơn hàng và xử lý đổi trả, khiếu nại hoặc tư vấn sau bán.

Thứ tư, đề tài mô hình hóa 5-10 quy trình đã chọn bằng BPMN, thể hiện rõ pool, lane, activity, event, gateway, data object và text annotation. Việc mô hình hóa giúp chuyển mô tả nghiệp vụ từ dạng văn bản sang dạng trực quan, hỗ trợ nhận diện các điểm chuyển giao, điểm ra quyết định và ngoại lệ trong vận hành.

Thứ năm, đề tài đề xuất sử dụng DMN để mô tả một số quyết định nghiệp vụ có tính lặp lại, chẳng hạn như phân loại đơn OTC/Rx, xác định đơn cần dược sĩ tư vấn, xử lý trường hợp thiếu tồn kho hoặc điều hướng đơn sang trạng thái ngoại lệ. Việc tách quyết định nghiệp vụ khỏi luồng quy trình giúp quy trình dễ kiểm soát và dễ điều chỉnh hơn.

Thứ sáu, đề tài xây dựng phương án triển khai thử trên WFMS/BPMS. Phương án chính là mô phỏng quy trình bằng Trello board để thể hiện trạng thái xử lý đơn hàng, người phụ trách, nhãn phân loại, checklist nghiệp vụ, rule tự động và các tình huống ngoại lệ như thiếu tồn kho, giao hàng không thành công hoặc phát sinh khiếu nại sau bán. Phương án mở rộng là sử dụng Camunda để thể hiện mô hình BPMN/DMN ở mức kỹ thuật cao hơn.

### 3.3. Kết quả kỳ vọng

Sau khi hoàn thành, đề tài dự kiến tạo ra các kết quả chính sau:

- Một business process landscape thể hiện tổng thể các nhóm quy trình quản trị, cốt lõi và hỗ trợ của FPT Long Châu.
- Một nhóm core process được chọn để phân tích sâu: bán thuốc OTC đa kênh gắn với giao hàng O2O và xử lý sau bán.
- Bộ đặc tả 5-10 quy trình nghiệp vụ chi tiết, có tác nhân tham gia, dữ liệu đầu vào, dữ liệu đầu ra, điểm quyết định và tình huống ngoại lệ.
- Các mô hình BPMN thể hiện pool, lane, data object và text annotation theo yêu cầu môn học.
- Một bảng quyết định DMN đề xuất cho việc phân loại đơn hàng và điều hướng xử lý.
- Một demo WFMS/BPMS thể hiện cách quản lý trạng thái đơn hàng, phân công người phụ trách và tự động hóa một vài nghiệp vụ cơ bản.

## Chương 4: Phương Pháp Nghiên Cứu

### 4.1. Phân tích tài liệu thứ cấp

Đề tài sử dụng phương pháp phân tích tài liệu thứ cấp làm phương pháp chính để thu thập thông tin. Nguồn tài liệu bao gồm báo cáo thường niên FPT Retail, các trang thông tin công khai của FPT Long Châu, chính sách giao hàng, chính sách thanh toán, chính sách đổi trả và các tài liệu lý thuyết liên quan đến quản trị quy trình nghiệp vụ.

Báo cáo thường niên FPT Retail được sử dụng để xác định bối cảnh doanh nghiệp, quy mô hoạt động, vai trò của Long Châu trong cơ cấu doanh thu và tốc độ mở rộng mạng lưới. Các chính sách công khai của Long Châu được sử dụng để nhận diện những bước nghiệp vụ có thể quan sát được từ bên ngoài, như điều kiện bán thuốc trực tuyến, phương thức thanh toán, xử lý giao hàng và điều kiện đổi trả.

Từ các tài liệu này, nhóm tổng hợp thông tin về mô hình bán lẻ đa kênh, điều kiện bán thuốc trực tuyến, phương thức thanh toán, quy trình giao hàng và các điều kiện đổi trả. Đây là cơ sở để xác định các tác nhân tham gia quy trình, các trạng thái đơn hàng, dữ liệu cần xử lý và những tình huống ngoại lệ có thể phát sinh.

Do đề tài không có quyền truy cập vào hệ thống nội bộ của Long Châu, một số chi tiết vận hành như SLA nội bộ, thuật toán định tuyến tồn kho, phân quyền nhân sự hoặc quy trình xử lý khiếu nại chi tiết được xây dựng dưới dạng giả định hợp lý dựa trên thông tin công khai và logic nghiệp vụ bán lẻ dược phẩm. Những giả định này sẽ được ghi rõ khi trình bày quy trình chi tiết để tránh nhầm lẫn giữa dữ liệu công khai và quy trình nội bộ thực tế.

### 4.2. Benchmark quy trình tương tự

Bên cạnh việc phân tích tài liệu của Long Châu, đề tài tham khảo thêm các mô hình quy trình tương tự trong bán lẻ đa kênh và giao hàng. Mục đích của benchmark không phải sao chép quy trình của doanh nghiệp khác, mà nhằm nhận diện các bước phổ biến trong xử lý đơn hàng O2O, tracking giao hàng, xử lý giao hàng thất bại và quản lý yêu cầu sau bán.

Các nội dung được đối chiếu gồm: tiếp nhận đơn từ nhiều kênh, xác minh thông tin khách hàng, kiểm tra tồn kho, lựa chọn điểm xử lý đơn, xác nhận thanh toán, cập nhật trạng thái giao hàng, xử lý trường hợp khách không nhận hàng và tiếp nhận khiếu nại sau bán. Những yếu tố này giúp nhóm kiểm tra tính đầy đủ của quy trình đề xuất cho Long Châu.

Trong quá trình benchmark, đề tài vẫn giữ phạm vi chính là bán thuốc OTC. Vì vậy, các bước đặc thù của ngành dược như phân loại OTC/Rx, tư vấn dược sĩ, kiểm tra điều kiện đổi trả và lưu vết thông tin tư vấn được ưu tiên hơn các bước bán lẻ thông thường.

### 4.3. Xây dựng business process landscape

Đối với business process landscape, nhóm sử dụng cách tiếp cận từ trên xuống. Trước hết, nhóm xác định các nhóm hoạt động chính của Long Châu từ báo cáo thường niên, mô hình kinh doanh và thông tin công khai. Sau đó, các hoạt động được phân loại thành ba nhóm: management processes, core processes và support processes.

Management processes được dùng để mô tả các quy trình định hướng và kiểm soát như quản trị chiến lược bán lẻ dược phẩm đa kênh, quản trị chất lượng dịch vụ, quản trị tuân thủ và quản trị rủi ro vận hành. Core processes mô tả các quy trình trực tiếp tạo giá trị cho khách hàng như tư vấn và bán thuốc, xử lý đơn hàng đa kênh, giao hàng, chăm sóc sau bán và dịch vụ sức khỏe mở rộng. Support processes mô tả các quy trình nền như quản lý tồn kho, quản lý nhà cung cấp, đào tạo nhân sự, vận hành hệ thống công nghệ và đối soát thanh toán.

Từ landscape này, nhóm chọn một core process group để phân tích sâu là bán thuốc OTC đa kênh gắn với giao hàng O2O và xử lý sau bán. Việc chọn một nhóm quy trình cụ thể giúp đề tài có phạm vi đủ hẹp để mô hình hóa chi tiết, đồng thời vẫn đủ rộng để thể hiện sự phối hợp giữa nhiều vai trò và hệ thống.

### 4.4. Mô hình hóa quy trình bằng BPMN và DMN

Sau khi thu thập và phân tích thông tin, đề tài sử dụng phương pháp mô hình hóa quy trình để chuyển các mô tả nghiệp vụ thành mô hình có cấu trúc. Công cụ chính là BPMN, được dùng để mô tả luồng công việc, vai trò của từng tác nhân, các điểm quyết định, dữ liệu liên quan và các tình huống ngoại lệ.

Trong mỗi quy trình BPMN, nhóm dự kiến thể hiện các thành phần chính gồm pool, lane, event, activity, gateway, data object và text annotation. Pool và lane giúp phân biệt các tác nhân như khách hàng, hệ thống đặt hàng, dược sĩ, nhà thuốc, cổng thanh toán, đơn vị giao hàng và CSKH. Data object giúp thể hiện các dữ liệu hoặc chứng từ đi qua quy trình, chẳng hạn giỏ hàng, ảnh toa thuốc, phiếu tư vấn, đơn hàng, biên nhận thanh toán, mã vận đơn hoặc ticket khiếu nại.

Đối với các quyết định có điều kiện rõ ràng, đề tài sử dụng DMN để biểu diễn dưới dạng bảng quyết định. Ví dụ, bảng quyết định có thể dựa trên các biến như có toa thuốc hay không, sản phẩm có thuộc nhóm kê đơn hay không, có cần tư vấn dược sĩ hay không, tình trạng tồn kho và hình thức nhận hàng. Kết quả đầu ra của quyết định có thể là nhiệm vụ tiếp theo, mức độ ưu tiên hoặc trạng thái ngoại lệ.

### 4.5. Mô phỏng quy trình trên WFMS/BPMS

Cuối cùng, đề tài đề xuất mô phỏng quy trình bằng WFMS/BPMS. Trello được sử dụng như công cụ demo chính vì dễ thể hiện trạng thái, nhãn, checklist, người phụ trách và rule tự động. Board Trello dự kiến gồm các trạng thái như mới tiếp nhận, chờ kiểm tra toa, chờ tư vấn dược sĩ, chờ xác nhận tồn kho, chờ thanh toán, đang soạn hàng, đang giao hoặc chờ nhận tại nhà thuốc, hoàn tất và ngoại lệ/khiếu nại.

Các rule tự động được đề xuất gồm: đơn có toa thì chuyển sang bước kiểm tra toa; đơn cần tư vấn thì phân công dược sĩ; đơn thiếu tồn kho thì chuyển sang trạng thái ngoại lệ; đơn đã thanh toán thì chuyển sang bước soạn hàng; đơn giao quá hạn thì tạo ticket CSKH. Những rule này giúp minh họa cách một số nghiệp vụ có thể được tự động hóa trong phạm vi môn học.

Camunda được đề xuất như hướng mở rộng để thể hiện đầy đủ hơn tinh thần BPMN/DMN. Nếu có đủ thời gian, nhóm có thể dựng một BPMN chính cho luồng order-to-delivery và một bảng DMN cho quyết định phân loại đơn hàng. Việc mô phỏng giúp kiểm tra xem quy trình đã có đủ trạng thái xử lý, điểm chuyển giao và cơ chế xử lý ngoại lệ hay chưa.

