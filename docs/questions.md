# Gợi ý câu hỏi FIFA 22 theo hướng gamer

Danh sách có 10 lựa chọn, tập trung vào người chơi Career Mode, người xây đội hình và fan muốn tìm hiểu rating trong FIFA 22. Đây là dữ liệu rating/hồ sơ trong game, không có kết quả trận đấu; vì vậy câu trả lời chỉ nói về FIFA 22, không chứng minh cầu thủ hay chiến thuật nào hiệu quả ngoài đời.

## Yêu cầu project

- Nhóm 3 người cần chọn 6 câu; mỗi người phụ trách 2 câu. Nhóm phải có ít nhất 1 câu ML.
- Mỗi câu không dùng ML cần ít nhất 2 tiêu chí D1–D6; toàn bộ các câu đã chọn cần bao phủ ít nhất 4 tiêu chí.
- Mỗi câu cần nêu ai sẽ dùng kết quả và vì sao. Trong notebook, giải thích tiền xử lý, báo số dòng sau mỗi bước làm thay đổi dữ liệu, trả lời bằng số liệu và có ít nhất hai biểu đồ có nhãn rõ.

**D1** kết hợp dữ liệu · **D2** reshape/thời gian · **D3** tạo biến mới · **D4** kiểm soát yếu tố gây nhiễu · **D5** định lượng bất định · **D6** kiểm tra độ bền.

## Phân công đã chốt

| Câu hỏi | Thành viên |
|---|---|
| U21 potential cao hơn mức kỳ vọng (ML) | Dương Hoài Đức |
| Chất lượng đội hình so với quỹ lương CLB | Nguyễn Đình Tuấn |
| Độ đa năng vị trí | Nguyễn Đình Tuấn |
| Hồ sơ pressing | Dương Hoài Đức |
| Reputation quốc tế và lương | Dương Danh Toàn |
| Lương nội/ngoại trong cùng giải | Dương Danh Toàn |

Các mô tả bên dưới là phương án tham khảo; câu hỏi thủ môn và các câu chưa giao vẫn là dự phòng. Tiêu chí triển khai nằm trong [`handoff/handoff_question_implementation.md`](handoff/handoff_question_implementation.md).

## Mô tả các câu hỏi và phương án

### 1. ML — Có thể tìm cầu thủ U21 có potential cao hơn mức kỳ vọng không?

- **Người dùng:** Người chơi Career Mode muốn tìm “viên ngọc ẩn” để phát triển.
- **Câu hỏi:** Trong các cầu thủ U21 cùng tuổi và `overall`, có thể sàng lọc người có `potential` cao bất thường từ kỹ năng và hồ sơ hiện tại không?
- **Target:** Chỉ trong nhóm U21, dùng train để ước lượng `potential` theo tuổi và `overall`; phần chênh giữa giá trị thực tế và dự kiến là residual. Gán nhóm cao bất thường theo ngưỡng residual xác định trên train rồi áp dụng cho test. Vì giá trị có thể trùng nhau, báo tỷ lệ dương thực tế.
- **Đặc trưng và rò rỉ:** Có thể dùng tuổi, `overall`, vị trí, kỹ năng và `league_name`. Loại `potential`, biến suy ra từ nó, giá trị/lương, ID, tên, URL và các cột đại diện trực tiếp cho độ nổi tiếng.
- **Thiết kế:** Xác nhận `sofifa_id` duy nhất; chia development/test 80/20 có shuffle trước khi tạo nhãn. Trong development dùng 5-fold `KFold`; mỗi fold chỉ fit mô hình `potential ~ age + overall` và ngưỡng residual trên phần train, rồi áp dụng cho validation. Không phân tầng bằng nhãn được tạo từ toàn bộ dữ liệu. So sánh `DummyClassifier`, baseline chỉ dùng tuổi và `overall`, cùng Logistic Regression và Random Forest. Đưa điền thiếu, chuẩn hóa và mã hóa category vào `Pipeline`/`ColumnTransformer`; đánh giá test một lần.
- **Đánh giá:** Dùng Average Precision (PR-AUC) vì nhóm “cao bất thường” ít hơn nhiều. Phân tích dự đoán sai theo tuổi/vị trí và diễn giải bằng permutation importance.
- **Tiêu chí:** ML.
- **Phụ trách:** Dương Hoài Đức

### 2. Câu lạc bộ nào có đội hình tốt so với quỹ lương?

- **Người dùng:** Người chơi Career Mode chọn đội cho thử thách ngân sách thấp.
- **Câu hỏi:** Sau khi xét quy mô đội hình và giải đấu, câu lạc bộ nào có chất lượng đội hình cao so với tổng `wage_eur`?
- **Cách làm:** Tạo thước đo chất lượng đội hình rồi tổng hợp lên `club_name`; so sánh lương dự kiến theo chất lượng, quy mô và `league_name`. Kiểm tra thứ hạng khi đo chất lượng bằng đội hình chính (ví dụ top 11) và toàn bộ cầu thủ. Làm phân tích chính ở các giải ít lương sàn, rồi kiểm tra lại trên toàn bộ dữ liệu.
- **Tiêu chí:** D3, D4, D6.
- **Phụ trách:** Nguyễn Đình Tuấn

### 3. Cầu thủ nào đa năng mà rating không giảm nhiều khi đổi vị trí?

- **Người dùng:** Người chơi thường đổi sơ đồ hoặc cần cầu thủ dự bị cover nhiều vị trí.
- **Câu hỏi:** Vị trí được liệt kê của cầu thủ có khớp với vị trí có rating cao nhất không, và ai có rating gần mức cao nhất ở nhiều vị trí?
- **Cách làm:** Chuyển rating theo vị trí sang dạng dài; tạo `best_position` và số vị trí có rating cách không quá 2 điểm so với mức cao nhất. So sánh theo tuổi và `overall`, báo khoảng tin cậy; thử ngưỡng 1, 2 và 3 điểm. Kiểm tra cách parse các giá trị dạng chuỗi như `89+3` và giá trị lỗi trước khi dùng.
- **Tiêu chí:** D2, D3, D4, D5, D6.
- **Phụ trách:** Nguyễn Đình Tuấn

### 4. Hồ sơ cầu thủ nào hợp với lối chơi pressing cao?

- **Người dùng:** Người chơi muốn chọn cầu thủ theo lối đá pressing.
- **Câu hỏi:** Trong cùng vị trí và mức `overall`, cầu thủ nào có hồ sơ thể hiện sức bền và khả năng gây áp lực tốt hơn?
- **Cách làm:** Tạo chỉ số pressing từ các cột như `power_stamina`, `mentality_aggression`, `movement_acceleration` và `movement_sprint_speed`; so sánh trong nhóm tuổi/vị trí/`overall` tương đồng. Thử nhiều cách đặt trọng số để xem thứ hạng có ổn định không.
- **Tiêu chí:** D3, D4, D6.
- **Lưu ý:** Kết quả cho biết hồ sơ rating phù hợp với pressing, không chứng minh cầu thủ đó giúp thắng trận.
- **Phụ trách:** Dương Hoài Đức

### 5. Thủ môn nào thiên về cản phá, thủ môn nào thiên về phát bóng?

- **Người dùng:** Người chơi chọn thủ môn theo cách triển khai bóng và phong cách phòng ngự.
- **Câu hỏi:** Trong nhóm thủ môn có tuổi và `overall` tương đương, hồ sơ cản phá (`goalkeeping_diving`, `goalkeeping_reflexes`, `goalkeeping_handling`, `goalkeeping_positioning`) khác hồ sơ phát bóng (`goalkeeping_kicking`) thế nào?
- **Cách làm:** Tạo hai thước đo từ rating thủ môn, so sánh chênh lệch và khoảng tin cậy; thử lại với các cách gộp chỉ số khác nhau. Phân tích thủ môn riêng vì một số rating cầu thủ sân bị thiếu theo cấu trúc dữ liệu.
- **Tiêu chí:** D3, D4, D5, D6.
- **Dự phòng:** Chưa phân công

### 6. Có đáng trả thêm lương cho cầu thủ có danh tiếng quốc tế cao không?

- **Người dùng:** Người chơi Career Mode cân nhắc chi phí lương khi chiêu mộ cầu thủ nổi tiếng.
- **Câu hỏi:** Với cầu thủ cùng tuổi, vị trí, giải đấu và `overall`, mức `wage_eur` của nhóm `international_reputation` cao hơn có khác biệt không?
- **Cách làm:** So sánh trong các nhóm `overall` tương đồng, đồng thời xét tuổi, vị trí và giải đấu; gộp mức reputation 3–5 nếu số cầu thủ quá ít. Kiểm tra lương sàn €500, báo khoảng tin cậy và xem kết luận có đổi khi thay cách kiểm soát `overall` hoặc lọc các giải có nhiều lương sàn không.
- **Tiêu chí:** D4, D5, D6.
- **Phụ trách:** Dương Danh Toàn

## Các câu khác

### 7. [Đã chọn] Trong cùng giải, cầu thủ ngoại có mức lương khác cầu thủ nội tương đương không?

- **Người dùng:** Người chơi Career Mode cân nhắc tuyển cầu thủ trong nước hay từ nước ngoài.
- **Cách làm:** Tạo bảng ánh xạ `league_name` sang quốc gia từ nguồn có thể trích dẫn; ghép và tạo biến “nội/ngoại” từ `nationality_name`. So sánh lương giữa cầu thủ cùng tuổi, vị trí và `overall` trong từng giải. Báo số dòng trước/sau ghép, khóa không khớp và khoảng tin cậy; kiểm tra ảnh hưởng của mức lương sàn.
- **Tiêu chí:** D1, D3, D4, D5, D6.
- **Phụ trách:** Dương Danh Toàn

### 8. Đội nào có đủ cầu thủ dự bị cho sơ đồ 4-3-3?

- **Người dùng:** Người chơi chọn CLB có đội hình và phương án thay người phù hợp sơ đồ.
- **Cách làm:** Reshape rating vị trí sang dạng dài; tính số cầu thủ ở mỗi CLB vượt một ngưỡng phù hợp cho từng vai trò trong 4-3-3. Điều chỉnh khi so sánh CLB có quy mô khác nhau; thử ngưỡng rating và sơ đồ khác để kiểm tra độ bền.
- **Tiêu chí:** D2, D3, D4, D6.
- **Phụ trách:** `[Thành viên]`

### 9. Với cầu thủ chạy cánh, `weak_foot` và `skill_moves` có liên hệ với độ linh hoạt giữa hai cánh không?

- **Người dùng:** Người chơi muốn chọn cầu thủ tấn công linh hoạt khi đổi cánh hoặc đổi cách rê bóng.
- **Cách làm:** Tạo chênh lệch giữa rating `lw` và `rw`; kiểm tra mối liên hệ với `preferred_foot`, `weak_foot` và `skill_moves` khi xét tuổi và `overall`. Báo khoảng tin cậy, thử ngưỡng khác nhau. Câu này có phần giao với câu 3, nên nhóm nên chọn một trong hai nếu muốn tránh trùng nội dung.
- **Tiêu chí:** D3, D4, D5, D6.
- **Phụ trách:** `[Thành viên]`

### 10. Quốc gia nào được đại diện nhiều trong đội hình FIFA 22 so với dân số?

- **Người dùng:** Fan muốn tìm hiểu cách các quốc gia được đại diện trong dữ liệu FIFA.
- **Cách làm:** Ghép `nationality_name` với dân số quốc gia năm 2021; tạo số cầu thủ trong dataset trên một triệu dân và so sánh theo nhóm tuổi/vị trí. Báo số dòng ghép được và tên quốc gia không khớp; kiểm tra độ bền khi gộp các vùng như England, Scotland, Wales và Northern Ireland hoặc bỏ nhóm quá nhỏ. Diễn giải là mức đại diện trong dataset, không phải số lượng tài năng ngoài đời.
- **Tiêu chí:** D1, D3, D4, D6.
- **Nguồn bổ sung:** [World Bank — Population, total](https://data.worldbank.org/indicator/SP.POP.TOTL).
- **Phụ trách:** `[Thành viên]`

## Ghi chú lựa chọn

Câu thủ môn và các câu 8–10 chưa được phân công. Handoff triển khai ghi tiêu chí nghiệm thu cho sáu câu đã chốt.

## Lưu ý dữ liệu và nguồn

- Báo cáo khả thi nhanh của nhóm cho biết file zip hiện có `players_22.csv`, chưa có các năm khác. Vì vậy không chọn câu so sánh qua nhiều phiên bản nếu chưa tải thêm dữ liệu.
- Nhiều cầu thủ có `wage_eur` bằng mức sàn €500; kiểm tra tỷ lệ này trước các phân tích lương. Một số rating của thủ môn thiếu theo cấu trúc, không nên xóa thủ môn khỏi mọi phân tích.
- Các rating theo vị trí có thể lưu dạng chuỗi; kiểm tra và ghi rõ quy tắc chuyển đổi trước khi tính toán.
- Hãy xin giảng viên duyệt dataset và xác minh giấy phép/nguồn thu thập. Dataset là rating được gán trong FIFA/SoFIFA; không có thống kê trận đấu để kết luận hiệu quả thật ngoài sân hoặc trong engine.
- Nếu dùng chủ đề đã có notebook công khai, ghi nguồn trong README và giải thích câu hỏi/phương pháp của nhóm khác gì. Ví dụ: [phân tích FIFA 22 trên GitHub](https://github.com/vikrampande7/FIFA22-DataAnalysis).
- [Kaggle — FIFA 22 Complete Player Dataset](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset)
- [Đề CSC17104 — Final Project](../docs/CSC17104_2026_Final_Project.pdf)
