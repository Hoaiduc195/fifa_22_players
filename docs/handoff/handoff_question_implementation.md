# Handoff triển khai câu hỏi nghiên cứu

Tài liệu này giao việc triển khai sáu câu hỏi đã phân công. README là nguồn chuẩn về thành viên và nội dung câu hỏi; dùng tên câu hỏi thay cho số thứ tự khi có khác biệt với danh sách phương án trong `docs/questions.md`.

## Quy ước chung

- Phân tích `data/raw/players_22.csv`, không sửa file gốc. Báo số dòng trước/sau mỗi bước lọc, ghép hoặc loại dữ liệu.
- Mỗi câu nêu người dùng và động cơ, trả lời bằng số liệu, có ít nhất hai biểu đồ với tiêu đề/nhãn trục, và nêu giới hạn diễn giải.
- Mỗi câu không dùng ML cần ít nhất hai tiêu chí D1–D6; sáu câu cần bao phủ ít nhất bốn tiêu chí. Với D5, báo độ bất định; với D6, kiểm tra độ bền.
- Kết quả mô tả FIFA 22/SoFIFA, không khẳng định hiệu quả ngoài đời hoặc quan hệ nhân quả.
- Notebook là nơi trình bày kết quả. Có thể dùng module/class khi logic được tái sử dụng; notebook phải gọi lại được. Thêm kiểm thử cho logic không tầm thường.
- Tái sử dụng `load_players`, `parse_position_rating`, `check_data_shape` và `missing_summary` trong `src/utils.py` khi phù hợp.

## Dương Hoài Đức

### Q1 — Sàng lọc cầu thủ U21 có potential cao hơn mức kỳ vọng

1. Giới hạn mẫu ở `age < 21`; xác minh `sofifa_id` duy nhất và báo cỡ mẫu theo vị trí.
2. Chia development/test 80/20, shuffle, `random_state=42` trước khi tạo nhãn.
3. Trên development, dùng 5-fold `KFold` có shuffle. Trong mỗi fold, fit `potential ~ age + overall` chỉ trên fold train; residual cao hơn phân vị 90 của residual train là nhóm dương. Áp cùng mô hình/ngưỡng cho validation. Không tạo nhãn hoặc ngưỡng từ toàn bộ dữ liệu trước khi chia.
4. Loại `potential`, biến suy ra từ nó, tài chính, ID/tên/URL, `international_reputation` và proxy danh tiếng khỏi features. Đưa imputation, chuẩn hóa và mã hóa vào pipeline.
5. So sánh Dummy, baseline tuổi/`overall`, Logistic Regression và Random Forest. Báo Average Precision, tỷ lệ dương, đường precision-recall và lỗi theo tuổi/vị trí. Dừng fold nếu thiếu một lớp và ghi rõ; không điều chỉnh ngưỡng sau khi xem test.
6. Đánh giá test một lần sau khi khóa cách tạo nhãn. Tính permutation importance trên development/validation, không dùng test để chọn features.

**Đạt khi:** chạy lại được từ đầu, không leakage, so sánh đủ baseline/model và trả lời câu hỏi bằng kết quả test. Đây là nhãn potential trong game, không phải dự báo sự nghiệp thật.

### Q4 — Hồ sơ cầu thủ phù hợp pressing

- Xác minh `power_stamina`, `mentality_aggression`, `movement_acceleration`, `movement_sprint_speed`, thang đo và dữ liệu thiếu.
- Chỉ số chính là trung bình đều bốn thuộc tính. So sánh theo vị trí, tuổi và `overall`, kèm cỡ mẫu.
- Kiểm tra độ nhạy bằng cách gộp hai chỉ số tốc độ thành một thành phần rồi lấy trung bình với stamina và aggression. Báo thay đổi thứ hạng.
- Đạt khi công thức tái lập được, có so sánh theo nhóm và không khẳng định hiệu quả trận đấu.

## Nguyễn Đình Tuấn

### Q2 — Chất lượng đội hình so với quỹ lương CLB

- Chi phí chính là tổng `wage_eur` toàn CLB. Nếu có lương thiếu, không gọi tổng phần còn lại là toàn bộ quỹ lương; báo CLB và dòng bị loại. Chỉ xét CLB có ít nhất 11 cầu thủ hợp lệ.
- Chất lượng chính là `overall` trung bình của 11 cầu thủ cao nhất. Gọi đây là “top 11 theo overall”, không phải đội hình hợp lệ theo vị trí.
- Ước lượng chi phí theo chất lượng, quy mô đội và `league_name`; mô tả rõ cách xếp hạng phần lương cao/thấp hơn dự kiến.
- Độ bền: thay chất lượng top 11 bằng trung bình toàn đội; báo tỷ lệ lương €500 theo CLB/giải và kiểm tra kết luận khi giới hạn ở các giải ít lương sàn.
- Đạt khi phạm vi chi phí rõ, số CLB bị loại được báo, có xếp hạng kèm độ bền và giới hạn của mức lương game.

### Q3 — Độ đa năng vị trí và mức giảm rating

- Chuyển rating sang dạng dài; xác minh 27 cột rating chỉ đại diện 11 cột khác nhau và lập ánh xạ để không đếm trùng.
- Dùng `parse_position_rating()`; báo cú pháp lỗi/giá trị thiếu. Phân tích chính dùng `base`, kiểm tra lại bằng `total`.
- Với cầu thủ sân, độ đa năng là số vai trò có rating cách mức cao nhất không quá 2 điểm. Thử ngưỡng 1 và 3; tách thủ môn.
- So sánh theo tuổi/`overall`, báo cỡ mẫu và khoảng tin cậy.
- Đạt khi cách xử lý rating tái lập được và kết luận không phụ thuộc riêng một ngưỡng.

## Dương Danh Toàn

### Q6 — Reputation quốc tế và mức lương

- Xem `international_reputation` là biến phân loại; báo cỡ mẫu và phân bố lương từng mức. Chỉ gộp mức thưa theo quy tắc đã nêu trước khi xem kết quả.
- Phân tích `log1p(wage_eur)`, điều chỉnh tuổi, vị trí chính, `league_name` và `overall`. Báo chênh lệch điều chỉnh, khoảng tin cậy 95% và cỡ mẫu.
- Báo tỷ lệ lương €500 theo nhóm và chạy lại khi loại mức sàn. Không gọi kết quả là “lương không hợp lý” hoặc tác động nhân quả.
- Đạt khi kết luận có điều chỉnh, bất định và kiểm tra ảnh hưởng lương sàn.

### Q7 — Lương theo quốc tịch so với quốc gia/vùng của giải

- Tạo ánh xạ `league_name` sang quốc gia/vùng từ nguồn có thể trích dẫn; ghi URL, ngày truy cập và quy tắc chuẩn hóa.
- So sánh `nationality_name` với quốc gia/vùng đã ánh xạ. Nhãn này chỉ mô tả quốc tịch trong dữ liệu, không phải tình trạng đăng ký hay tuyển dụng. Giữ trường hợp chưa rõ ở trạng thái chưa phân loại.
- Kiểm tra quan hệ ghép; báo số dòng trước/sau, giải không ghép được và tỷ lệ từng nhóm. Loại giải đa quốc gia/không rõ phạm vi khỏi phân tích chính nếu chưa có quy tắc nhất quán.
- So sánh `log1p(wage_eur)` trong cùng giải, điều chỉnh tuổi, vị trí và `overall`; báo chênh lệch, khoảng tin cậy 95%, cỡ mẫu và độ nhạy với mức €500.
- Đạt khi nguồn, độ bao phủ và quy tắc nội/ngoại tái lập được; kết luận chỉ áp dụng cho nhóm ghép hợp lệ.

## Bàn giao

- Mỗi thành viên nộp notebook có kết quả; module/class được phép khi notebook gọi lại được. Tránh sửa đồng thời cùng một notebook, rồi ghép các phần sau khi rà soát.
- Chạy lại từ kernel sạch; xác nhận bảng/biểu đồ tái tạo được, đường dẫn dữ liệu hoạt động và CSV không nằm trong Git.
- Một thành viên khác rà câu hỏi, phép tính, số dòng bị loại, nhãn biểu đồ và giới hạn diễn giải.
- Nếu thiếu cột hoặc nguồn ghép không đủ tin cậy, ghi bằng chứng và báo nhóm trước khi đổi định nghĩa câu hỏi.
