# LLM Usage Log (Nhật ký sử dụng công cụ AI / LLM)

> **Môn học:** CSC17104 – Programming for Data Science
>
> **Quy định:** Ghi nhận mọi lần sử dụng các công cụ AI (ChatGPT, Claude, Gemini, Copilot...) theo đúng yêu cầu liêm chính học thuật tại Mục 6 của đề cương đồ án.

---

## Bảng tổng hợp các lần sử dụng LLM

| Ngày / Thời điểm | Thành viên | Công cụ LLM | Nội dung câu hỏi / Prompt | Cách sử dụng / Thay đổi câu trả lời | Mục đích |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-10-21 | Cả nhóm | Antigravity (Gemini) | "nói cho tôi biết tôi cần làm gì @docs/CSC17104_2026_Final_Project.pdf" & "bạn cấu trúc thư mục ở với project name là fifa_22_players" | Tự động phân tích đề bài, tạo khung thư mục chuẩn và các template ban đầu theo rubric môn học. Nhóm tự điền thông tin và thực hiện phân tích dữ liệu. | Khởi tạo cấu trúc dự án & nắm rõ yêu cầu đồ án |
| 2026-11-01 | Nguyễn Đình Tuấn | ChatGPT | "Gợi ý câu hỏi theo hướng người chơi FIFA/Career Mode và soạn README cho project." | Dùng nội dung làm bản nháp câu hỏi và README; nhóm cần xác nhận phân công, kiểm tra giấy phép/nguồn, đối chiếu cột với CSV, tự chạy phân tích và thay các placeholder bằng kết quả của nhóm. | Brainstorm câu hỏi và soạn tài liệu dự án |
| 2026-11-01 | Dương Danh Toàn | ChatGPT | "Soạn handoff giao việc cho mục 3.1 Data collection và 3.2 Data exploration; cập nhật hướng dẫn theo môi trường min_ds-env." | Dùng làm bản nháp checklist và tiêu chí bàn giao; đối chiếu với PDF môn học, sửa theo cấu trúc repo và môi trường chung, rồi nhờ Antigravity review. Nhóm tự xác minh nguồn, giấy phép, dữ liệu và phê duyệt dataset. | Soạn tài liệu phân công |
| 2026-11-01 | Dương Hoài Đức | Antigravity CLI (Gemini 3.8 Flash, qua Herdr) | "Review README và handoff 3.1–3.2 theo đề cương; kiểm tra độ chính xác, khả thi và đường dẫn." | Dùng góp ý để sửa cách tìm thư mục gốc trong notebook, tiêu chí hoàn thành phần thu thập và các kiểm tra đặc thù FIFA; reviewer xác nhận bản cuối đạt. | Rà soát handoff |
| 2026-11-01 | Nguyễn Đình Tuấn | ChatGPT | "So sánh min_ds-env.yml của bài lab với môi trường Conda của project." | Dùng file môi trường của bài lab làm cấu hình `environment.yml` trong repo và cập nhật lệnh kích hoạt trong README; nhóm cần xác nhận các gói phù hợp với công việc thực tế. | Chuẩn hóa môi trường project |
| 2026-11-19 | Dương Hoài Đức | OpenAI Codex | Hỏi cách tính `potential` kỳ vọng bằng hồi quy tuyến tính, cách cài đặt hàm `primary_position` và sửa lỗi import module từ `src/utils.py`. | Tham khảo giải thích cú pháp `LinearRegression`, viết hàm helper `primary_position` trong `src/utils.py` và sửa lỗi `sys.path` để notebook gọi được module dùng chung. | Sửa lỗi & cài đặt hàm dùng chung |
| 2026-11-23 | Dương Hoài Đức | OpenAI Codex | Rà soát phần có AI hỗ trợ trong nhánh hiện tại, chỉnh README theo sáu câu đã chốt và bỏ số thứ tự câu hỏi. | Dùng Codex để rà lịch sử Git và nhật ký, cập nhật phạm vi và phân công trong README, rồi bổ sung các mục ghi nhận này. | Rà soát và cập nhật tài liệu |
| 2026-11-23 | Nguyễn Đình Tuấn | ChatGPT | Hỏi cách dùng `pd.melt` trong pandas để đưa 27 cột rating vị trí về dạng dài và sửa lỗi tách chuỗi `89+3` trong hàm `parse_position_rating`. | Hiểu cách truyền `id_vars`/`value_vars` vào `melt` và xử lý trường hợp ô không có dấu `+` hoặc `-` khi tách chuỗi rating. | Tra cứu hàm thư viện & sửa lỗi xử lý chuỗi |
| 2026-11-24 | Nguyễn Đình Tuấn | ChatGPT | Hỏi cách tính khoảng tin cậy 95% bằng `scipy`/`numpy` khi so độ đa năng theo nhóm tuổi và giải thích ý nghĩa tỷ lệ lương thực tế / dự kiến từ hồi quy log. | Dùng gợi ý để kiểm tra lại công thức tính khoảng tin cậy và diễn giải đúng kết quả tỷ lệ quỹ lương CLB theo thang log. | Giải thích khái niệm thống kê |
| 2026-11-23 | Dương Danh Toàn | ChatGPT | Hỏi cách truyền biến phân loại vào `statsmodels.formula.api.ols` bằng `C(...)` và giải thích lỗi `KeyError` khi ghép bảng giải đấu theo cờ CLB. | Áp dụng cú pháp `C(overall)` để kiểm soát từng mức `overall` và sửa lại bước chuẩn hóa khóa ghép trước khi `merge`. | Cú pháp thư viện & sửa lỗi ghép bảng |
| 2026-11-24 | Dương Danh Toàn | ChatGPT | Hỏi ý nghĩa của `cov_type='HC3'` trong `statsmodels` và cách quy đổi hệ số hồi quy `log1p(wage_eur)` sang phần trăm chênh lệch. | Hiểu cách đọc sai số chuẩn bền với phương sai thay đổi và công thức `expm1(beta) * 100` để báo cáo chênh lệch lương kèm khoảng tin cậy 95%. | Giải thích thống kê & đọc kết quả |
| 2026-11-25 | Dương Hoài Đức | OpenAI Codex, Antigravity CLI (qua Herdr) | Soạn slide thuyết trình FIFA 22 ngắn gọn và nhờ Antigravity rà soát qua 10 vòng. | Codex chuyển kết quả đã lưu trong các notebook của nhóm thành slide, thiết kế bố cục và xuất PDF. Antigravity đối chiếu số liệu, cách diễn giải và bố cục. | Chuẩn bị tài liệu thuyết trình |
| 2026-11-25 | Dương Hoài Đức | OpenAI Codex, ImageGen, Antigravity CLI (qua Herdr) | Mở rộng slide để nêu động cơ, người quan tâm và cách đọc phát hiện của từng câu; thêm ảnh và biểu đồ. | Codex dàn trang và trực quan hóa số liệu đã lưu. ImageGen tạo sáu cảnh bóng đá minh họa được ghi chú trên slide. Antigravity rà soát nội dung, biểu đồ và bản PDF. | Chuẩn bị bản trình bày mở rộng |
| 2026-11-25 | Dương Hoài Đức | OpenAI Codex, Antigravity CLI (qua Herdr) | Mở rộng slide lên ít nhất 30 trang, dùng ảnh thật và trình bày kỹ hơn từng câu hỏi. | Codex đối chiếu kết quả notebook đã lưu, bổ sung phương pháp, phát hiện, biểu đồ và ảnh Unsplash có ghi nguồn. Antigravity rà lại số liệu, thang biểu đồ và bố cục; Codex chỉnh theo góp ý. | Chuẩn bị bản trình bày 35 trang |
| 2026-11-30 | Dương Hoài Đức | Antigravity CLI (Gemini 4) | Hỏi cách viết hàm `run_cv` gom vòng lặp 5-fold CV trong `03_u21_potential.ipynb`, sửa lỗi lệnh xuất PDF và đồng bộ số liệu/biểu đồ lên slide. | Dùng gợi ý để gom vòng lặp CV cho gọn, sửa lỗi đường dẫn và cập nhật lại slide `docs/slides/slides.html` kèm `slides.pdf`. | Sửa lỗi, tối ưu hàm & đồng bộ slide |

---

## Hướng dẫn cập nhật nhật ký cho các thành viên

Mỗi khi bạn hỏi LLM về:
1. **Giải thích khái niệm** (vd: Permutation Importance vs Feature Importance, Bootstrap Confidence Interval).
2. **Giải thích thông báo lỗi hoặc warning** (vd: lỗi hội tụ của mô hình, shape mismatch).
3. **Cú pháp hàm thư viện** (vd: cách viết ColumnTransformer trong scikit-learn).

Hãy thêm một dòng vào bảng trên với:
- **Công cụ:** Tên công cụ bạn đã hỏi.
- **Prompt:** Nội dung bạn đã hỏi.
- **Cách sử dụng:** Tóm tắt bạn đã áp dụng câu trả lời đó như thế nào vào code hoặc hiểu bài ra sao.
