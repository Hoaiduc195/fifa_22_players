# Handoff: Hoàn thành mục 3.1 và 3.2

> Tài liệu này chia việc chuẩn bị **Data collection** (mục 3.1) và **Data exploration** (mục 3.2) theo đề cương CSC17104. Đây là hướng dẫn công việc, không phải phần kết quả để nộp nguyên văn. Hãy kiểm tra thông tin từ dữ liệu và nguồn trước khi đưa vào notebook.

## Mục tiêu

Hoàn thành notebook có thể chạy lại, giải thích được nguồn gốc dữ liệu, mô tả chất lượng dữ liệu và đưa ra các nhận xét ban đầu để nhóm chọn câu hỏi nghiên cứu.

Nhóm chưa chốt câu hỏi. Vì vậy, phần khám phá hiện tại là bước khảo sát ban đầu. Sau khi chọn câu hỏi, bổ sung phân tích sâu cho các cột liên quan. Không trình bày nhận xét ban đầu như câu trả lời cuối cùng.

## File và đầu ra

| File hoặc thư mục | Việc cần làm |
|---|---|
| `data/raw/players_22.csv` | Tải file từ [trang Kaggle](https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset). Giữ nguyên file gốc và không commit CSV lên Git. |
| `notebooks/01_collection_exploration.ipynb` | Notebook cuối cùng chứa cả mục `3.1 Data collection` và `3.2 Data exploration`. Tạo thư mục `notebooks/` nếu repo chưa có. |
| `src/utils.py` | Đã có `missing_summary(df)` và `check_data_shape(df, step_name)`. Tái sử dụng nếu phù hợp; không cần tạo thêm module chỉ để bọc một dòng pandas. |
| `docs/handoff_3_1_3_2.md` | Handoff này; giữ lại để các thành viên theo cùng phạm vi và tiêu chí hoàn thành. |

Để tránh xung đột khi hai người cùng làm, mỗi người có thể soạn nháp riêng trong `notebooks/drafts/` rồi ghép phần đã hoàn tất vào `01_collection_exploration.ipynb`. Notebook cuối là đầu ra chính; xóa các bản nháp trùng lặp trước khi nộp. Không sửa chung một notebook cùng lúc nếu chưa thống nhất cách phối hợp.

## Phân công đề xuất

Điền tên thành viên sau khi nhóm thống nhất. Việc phụ trách 3.1 hoặc 3.2 không thay cho phần sở hữu câu hỏi nghiên cứu sau này.

| Người phụ trách | Phạm vi | Đầu ra |
|---|---|---|
| Thành viên A: `[Tên]` | Mục 3.1 — nguồn gốc và bối cảnh dữ liệu | Nội dung Markdown có dẫn nguồn trong notebook; kiểm tra giấy phép và tình trạng duyệt dataset. |
| Thành viên B: `[Tên]` | Mục 3.2 — kiểm tra và khám phá dữ liệu | Các cell pandas/NumPy, bảng tóm tắt, một số biểu đồ phù hợp và phần tổng kết 3–5 nhận xét. |
| Thành viên C: `[Tên]` | Tích hợp và rà soát | Ghép notebook, kiểm tra đường dẫn và kết quả, chạy lại từ đầu, xác nhận CSV không bị sửa hoặc commit. |

## Task A — Data collection (mục 3.1)

Trong notebook, tạo mục `3.1 Data collection` và trả lời các nội dung sau bằng Markdown ngắn gọn, có nguồn kiểm chứng:

1. **Chủ đề:** Dữ liệu nói về điều gì và bối cảnh thực tế nào được đại diện? Nêu rõ đây là hồ sơ/chỉ số cầu thủ trong FIFA 22; các rating trong game không phải kết quả trận đấu hay phép đo trực tiếp phong độ ngoài đời.
2. **Nguồn:** Ghi nền tảng và URL đầy đủ, người đăng hoặc tổ chức gốc, ngày xuất bản/cập nhật nếu nguồn có cung cấp, và ngày nhóm tải/truy cập dataset. Dataset Kaggle mô tả dữ liệu có nguồn từ SoFIFA; hãy kiểm tra phần mô tả/metadata và dẫn nguồn tương ứng, không tự suy đoán chi tiết còn thiếu.
3. **Giấy phép:** Ghi chính xác tên giấy phép, liên kết và yêu cầu ghi công hoặc hạn chế sử dụng. Nếu Kaggle không nêu rõ giấy phép hoặc nhóm chưa xác minh được, đánh dấu là cần xác minh và hỏi giảng viên trước khi nộp.
4. **Cách thu thập và phạm vi:** Tách bạch cách **nhóm tải file từ Kaggle** với cách **tác giả dataset thu thập dữ liệu ban đầu**. Ghi quần thể, thời gian bao phủ và phương pháp thu thập theo nguồn. Nếu nguồn không nói rõ, nêu giới hạn thông tin; không tự gọi là scraping hay khẳng định thời điểm thu thập.
5. **Lý do chọn:** Nêu lý do thực tế của nhóm, gắn với chủ đề FIFA/bóng đá và khả năng phân tích từ các cột sẵn có.
6. **Hạn chế đã biết:** Ghi các giới hạn được nguồn xác nhận hoặc quan sát được, chẳng hạn dữ liệu chỉ gồm một phiên bản FIFA 22, không có kết quả trận đấu, và giá trị `value_eur`/`wage_eur` là giá trị trong game. Phân biệt rõ thông tin từ nguồn với nhận xét của nhóm.

Đề cương yêu cầu dataset công khai, có nguồn gốc và giấy phép phù hợp; README hiện đánh dấu việc duyệt dataset là đang chờ. Vì đây là dữ liệu rating trong trò chơi, nhóm cần xác nhận với giảng viên rằng dataset đáp ứng yêu cầu môn học trước khi xem đây là lựa chọn cuối cùng.

**Tiêu chí hoàn thành:** các nhận định về tác giả, giấy phép, phạm vi và cách thu thập đều có nguồn; không có thông tin được đoán để lấp chỗ trống. Trong bản nháp có thể ghi `chưa xác minh` để theo dõi, nhưng chưa thể đánh dấu mục 3.1 là hoàn tất hoặc chốt dataset khi giấy phép/quyền sử dụng hay phê duyệt của giảng viên còn bỏ ngỏ. Nếu nguồn không công bố cách thu thập ban đầu, sau khi kiểm tra metadata hãy ghi rõ đây là giới hạn thông tin.

## Task B — Data exploration (mục 3.2)

Mở đúng file `data/raw/players_22.csv`, giữ nguyên dữ liệu gốc và tổ chức notebook theo các tiểu mục dưới đây. Khảo sát sâu các cột có khả năng liên quan đến câu hỏi sau này; tóm tắt phần còn lại, không tạo một biểu đồ cho từng cột.

### 1. Tổng quan

- Tính số dòng, số cột và xác minh một dòng đại diện cho điều gì.
- Đối chiếu kích thước thực tế với yêu cầu ở mục 2 của đề cương (khoảng 3.000 dòng và 10 cột trở lên); không dùng lại số liệu sơ bộ trong README thay cho kết quả chạy trên CSV.
- In kiểu dữ liệu và lập danh mục các cột: tên, kiểu, ý nghĩa ngắn gọn nếu xác minh được. Mô tả kỹ hơn các cột quan trọng; đánh dấu `chưa xác minh` thay vì đoán ý nghĩa.
- Kiểm tra dòng trống, dòng trùng hoàn toàn và ID cầu thủ trùng riêng biệt. Báo cáo số lượng; chưa xóa nếu chưa xác định nguyên nhân và ảnh hưởng.
- Liệt kê các cột có thể cần chuyển kiểu hoặc loại bỏ về sau, kèm lý do. Ở bước khám phá, chưa sửa trực tiếp CSV gốc.

### 2. Cột số

- Với các cột liên quan, xem số lượng giá trị, trung bình/trung vị, độ phân tán, min/max và hình dạng phân phối.
- Kiểm tra min/max có hợp lý không; tìm giá trị placeholder hoặc bất khả thi nếu có.
- Có thể dùng IQR hoặc z-score để đánh dấu **ứng viên ngoại lệ**. Không tự động xóa ngoại lệ: ghi rõ cách phát hiện và kiểm tra xem đó là lỗi hay giá trị hợp lệ.
- Dùng một số histogram hoặc boxplot có mục đích; không vẽ hàng loạt để đủ số lượng.

### 3. Cột phân loại

- Với các cột liên quan, kiểm tra số lượng nhãn, nhãn phổ biến, nhãn hiếm và độ cân bằng.
- Tìm khác biệt cách viết hoặc nhãn không nhất quán. Chỉ đề xuất chuẩn hóa sau khi nêu quy tắc; không ghi đè dữ liệu gốc.

### 4. Giá trị thiếu

- Báo cáo số lượng và tỷ lệ thiếu theo cột; có thể dùng `missing_summary(df)` trong `src/utils.py`.
- Kiểm tra cột thiếu cùng nhau hay thiếu theo nhóm cầu thủ. Phân biệt giá trị thiếu có ý nghĩa cấu trúc với lỗi dữ liệu nếu đủ căn cứ.
- Đề xuất cách xử lý theo từng nhóm/cột; không xóa toàn bộ dòng có bất kỳ giá trị thiếu nào.

### 5. Kiểm tra riêng cho bộ FIFA 22

Các điểm dưới đây là giả thuyết cần kiểm tra trên CSV thật, không phải kết luận có sẵn:

- Nếu có cột `sofifa_id`, kiểm tra ID bị thiếu hoặc trùng và xác minh ID có phù hợp để nhận diện bản ghi hay không.
- So sánh tỷ lệ thiếu của các chỉ số kỹ năng theo nhóm thủ môn và cầu thủ sân; không coi thiếu có cấu trúc là lỗi trước khi kiểm tra.
- Kiểm tra kiểu dữ liệu của các cột rating theo vị trí và xem có giá trị dạng `89+3` không. Nếu nhóm dùng các cột này sau này, mô tả và kiểm tra quy tắc chuyển đổi trước khi áp dụng.
- Kiểm tra phân bố `wage_eur`, đặc biệt số lượng và tỷ lệ giá trị ở mức €500. Đây là điểm cần xác minh lại trên file nhóm tải, không dùng nhận xét sơ bộ trong README như kết quả cuối.

### 6. Mối quan hệ và tổng kết

- Khảo sát tương quan số, bảng chéo hoặc thống kê nhóm cho một số tổ hợp có ý nghĩa. Ghi nhận đây là mối liên hệ trong dataset, không kết luận quan hệ nhân quả.
- Kết thúc mục 3.2 bằng **3–5 nhận xét chính**, các vấn đề chất lượng nghiêm trọng, kế hoạch preprocessing và những kiểu quan hệ có thể giúp nhóm hình thành câu hỏi.
- Khi nhóm chốt câu hỏi, quay lại bổ sung phân tích sâu cho các cột phục vụ những câu hỏi đó.

**Hoàn thành khi:** notebook trình bày đủ các khía cạnh phù hợp trong đề cương; số liệu đều được tính từ file thật; quyết định xử lý còn để ngỏ được giải thích; phần tổng kết có 3–5 nhận xét cụ thể, không chỉ liệt kê tên biểu đồ.

## Module và hàm nên dùng

Không cần thư viện mới; `environment.yml` đã có pandas, NumPy, Matplotlib và seaborn. Dùng pandas làm chính, NumPy cho phép tính cần thiết, và Matplotlib/seaborn cho biểu đồ được chọn.

| Mục đích | Hàm/API phù hợp |
|---|---|
| Đọc CSV | `pandas.read_csv()`; lưu đường dẫn bằng `pathlib.Path`. |
| Kích thước, kiểu và thống kê tổng quan | `df.shape`, `df.info()`, `df.dtypes`, `df.describe(include="all")`. |
| Dòng trùng và dữ liệu thiếu | `df.duplicated()`, `df.isna()`, `missing_summary(df)`. |
| Phân loại | `df[column].nunique()`, `value_counts(dropna=False)`. |
| Nhóm và mối quan hệ | `groupby()`, `pd.crosstab()`, `corr(numeric_only=True)`. |
| Theo dõi kích thước sau thay đổi | `check_data_shape(df, "mô tả bước")`; nếu chưa lọc hoặc bỏ dòng thì không cần gọi lặp lại. |

Chỉ thêm hàm vào `src/utils.py` nếu cùng một thao tác được dùng lại hoặc giúp notebook dễ đọc hơn. Ví dụ có thể thêm `load_players(path)` để tập trung việc đọc file và báo lỗi thiếu file; không bắt buộc phải tách các phép tính chỉ dùng một lần khỏi notebook.

## Quy ước chạy và kiểm tra

1. Tải CSV vào `data/raw/players_22.csv`; không đổi tên hoặc sửa file gốc.
2. Khởi động JupyterLab từ repo như README hướng dẫn. Current working directory của kernel có thể là thư mục gốc hoặc `notebooks/`, nên xác định root trước khi đọc CSV hay import `src.utils`:

   ```python
   from pathlib import Path
   import sys
   import pandas as pd

   PROJECT_ROOT = Path.cwd()
   while PROJECT_ROOT != PROJECT_ROOT.parent and not (
       (PROJECT_ROOT / "environment.yml").is_file()
       and (PROJECT_ROOT / "src").is_dir()
   ):
       PROJECT_ROOT = PROJECT_ROOT.parent
   if not (
       (PROJECT_ROOT / "environment.yml").is_file()
       and (PROJECT_ROOT / "src").is_dir()
   ):
       raise FileNotFoundError("Không tìm thấy thư mục gốc fifa_22_players.")

   DATA_PATH = PROJECT_ROOT / "data" / "raw" / "players_22.csv"
   if not DATA_PATH.is_file():
       raise FileNotFoundError(f"Không tìm thấy CSV: {DATA_PATH}")

   if str(PROJECT_ROOT) not in sys.path:
       sys.path.insert(0, str(PROJECT_ROOT))
   ```

   Sau đó đọc bằng `pd.read_csv(DATA_PATH)` và import helper bằng `from src.utils import missing_summary, check_data_shape`. Đoạn tìm root dùng được từ notebook chính lẫn notebook nháp trong `notebooks/drafts/`. Không ghi đường dẫn máy cá nhân.
3. Chạy các cell theo thứ tự, rồi chọn **Restart Kernel and Run All** để kiểm tra notebook từ trạng thái sạch.
4. Nếu có thao tác lọc, gộp, bỏ dòng hoặc đổi kiểu làm thay đổi dữ liệu, báo cáo số dòng trước/sau và lý do. Ưu tiên tạo DataFrame mới thay vì ghi đè file raw.
5. Trước khi commit, kiểm tra `git status` để chắc chắn CSV không được đưa vào Git. Chỉ commit notebook, mã nguồn hoặc tài liệu cần thiết.

## Checklist bàn giao

- [ ] Thành viên A hoàn tất nội dung 3.1 và kiểm tra các nguồn/giấy phép.
- [ ] Nhóm xác nhận với giảng viên việc dataset có đáp ứng yêu cầu môn học.
- [ ] Thành viên B hoàn tất các kiểm tra 3.2 và viết 3–5 nhận xét.
- [ ] Thành viên C ghép các phần vào `notebooks/01_collection_exploration.ipynb`.
- [ ] Notebook chạy lại từ đầu không cần đường dẫn riêng trên máy một thành viên.
- [ ] CSV gốc vẫn nằm local trong `data/raw/` và không bị commit.
- [ ] Sau khi chốt câu hỏi, nhóm bổ sung khám phá cho các cột liên quan và cập nhật README theo yêu cầu nộp bài.
