# Kịch bản thuyết trình: Làm HLV ví mỏng thì phải biết số

CSC17104 · FIFA 22 Career Mode · Dương Hoài Đức, Nguyễn Đình Tuấn, Dương Danh Toàn

**Thời lượng ước tính:** 25 đến 28 phút nếu nói khoảng 40 đến 50 giây mỗi slide nội dung, 10 giây mỗi slide chuyển chặng. Kịch bản viết theo lối nói, các bạn nên đọc thử rồi sửa lại cho đúng giọng của mình.

**Gợi ý phân công người nói:** Đức: slide 1–8 và 18–35. Tuấn: slide 9–17 và 36–47. Toàn: slide 48–64. Có thể đổi người, chỉ cần giữ nguyên chỗ chuyển lời.

**Mẹo:** ở slide 2 các bong bóng chat hiện lần lượt nên đọc theo từng câu. Ở các slide kết quả, đọc con số chính rồi dừng một nhịp để người nghe nhìn biểu đồ.

## Mở đầu (Đức)

**Slide 1 · Trang bìa**

Dạ em chào thầy cô và các bạn. Nhóm em gồm Đức, Tuấn và Toàn. Đề tài hôm nay là “Làm HLV ví mỏng thì phải biết số”. Tụi em dùng dữ liệu 19.239 cầu thủ trong FIFA 22 Career Mode để đi hết một vòng đời Data Science: thu thập, khám phá, đặt câu hỏi, phân tích và tổng kết.

**Slide 2 · Ngày đầu nhận ghế HLV**

Bắt đầu bằng một tình huống. Bạn vừa nhận ghế HLV. Chủ tịch muốn đội trẻ có tương lai, pressing mạnh, dự bị đá đâu cũng được. Bạn hỏi ngân sách thì nghe là mỏng, rất mỏng, và đừng trả lương cao chỉ vì cầu thủ nổi tiếng. Phản xạ của bạn là mở Python. Trực giác bóng đá thì vui nhưng dễ sai, nên cả đồ án là kiểm tra những trực giác đó bằng dữ liệu, theo các bước có thể làm lại được.

**Slide 3 · Phân công**

Về phân công: Đức làm câu 1 và 2, về tìm cầu thủ trẻ và pressing. Tuấn làm câu 3 và 4, về quỹ lương của CLB và độ đa năng. Toàn làm câu 5 và 6, về danh tiếng và ngoại binh. Còn thu thập, khám phá dữ liệu và rà soát số liệu giữa các notebook là việc chung của cả nhóm.

**Slide 4 · Lộ trình**

Bài làm đi theo năm chặng, góc phải mỗi slide cho biết mình đang ở chặng nào. Các chặng 2, 3, 4 không đi một chiều, làm đến đâu phát hiện thêm thì quay lại sửa. Riêng chặng 4, mỗi câu hỏi chạy một vòng nhỏ: bài toán, chuẩn bị, phương pháp, kết quả, kiểm tra, chốt. Công cụ gồm Python, pandas, scikit-learn, statsmodels, và sáu notebook chạy theo thứ tự trên GitHub.

## Chặng 1: Thu thập (Đức)

**Slide 5 · Chuyển chặng**

Chặng đầu tiên là thu thập dữ liệu. Trước khi tin một con số, phải biết nó từ đâu ra.

**Slide 6 · Nguồn gốc dữ liệu**

Bộ dữ liệu có 19.239 cầu thủ, 110 cột, file players\_22.csv nặng 13 MB, giấy phép CC0. Nguồn là bộ FIFA 22 Complete Player Dataset của Stefano Leone trên Kaggle, được cào từ SoFIFA lúc game mới ra, tháng 9 đến 10 năm 2021. File CSV không đưa lên Git mà tải về thư mục data/raw. Tụi em chọn bộ này vì cả nhóm chơi Career Mode nên hiểu ý nghĩa các cột, đủ lớn và đủ nhiều kiểu dữ liệu, và các câu hỏi gắn với quyết định thật của người chơi.

**Slide 7 · Từ điển dữ liệu**

110 cột chia thành các nhóm: định danh, rating, tiền trong game, kỹ năng, vị trí, CLB và giải, và một số cột khác như quốc tịch, danh tiếng. Giới hạn em muốn nói ngay từ đầu: đây là rating mô phỏng của game, không phải thống kê trận đấu hay hợp đồng thật, nên mọi kết luận chỉ đúng trong thế giới FIFA 22. Đơn vị thời gian của lương cũng chưa được xác minh.

## Chặng 2: Khám phá (Tuấn)

**Slide 8 · Chuyển chặng**

Chặng 2 là khám phá dữ liệu, tức là đi tìm những chỗ có thể làm sai kết quả trước khi chúng làm sai mình. Phần này do Tuấn trình bày.

**Slide 9 · Khám sức khỏe tổng quát**

Kiểm tra ban đầu thì dữ liệu khá sạch: không trùng hoặc thiếu sofifa\_id, không dòng trùng hoàn toàn, không giá trị giả như −1 hay “?”. Có 27 trên 110 cột có ô thiếu. Các giá trị đều hợp lý, ví dụ overall từ 47 đến 93, và cầu thủ lớn nhất 54 tuổi là K. Miura chứ không phải lỗi. Có vài lỗi nhỏ: 20 tên dài bị trùng nhưng khác ngày sinh nên chỉ tin sofifa\_id, 36 nhãn trong player\_tags dính ký tự lạ, và 7 tên giải viết không nhất quán. Sạch chưa có nghĩa là dùng ngay được, nên các slide sau là năm vấn đề thực sự.

**Slide 10 · Phân phối**

Overall, potential, tuổi, chiều cao, cân nặng khá cân đối, độ lệch dưới 0,5, nên dùng trung bình được. Lương thì khác. Lương trung bình là 9.018 euro nhưng trung vị chỉ 3.000 euro, độ lệch từ 6,5 đến 8,2. Sau khi lấy log, độ lệch còn 0,47, nên tụi em phân tích lương trên thang log.

**Slide 11 · Vấn đề 1: thủ môn**

Vấn đề đầu tiên là thủ môn. Có 1.068 dòng bị đánh dấu ngoại lệ ở chỉ số thể lực, trong đó 1.066 là thủ môn. Thủ môn đứng khung thành nên thể lực thấp là bình thường, nhưng khi trộn chung thì công thức IQR coi họ là bất thường. Tụi em đánh dấu chứ không xóa, vì kiểm tra thấy không có ngoại lệ nào do nhập sai, và tách cầu thủ sân 17.107 người khỏi thủ môn 2.132 người khi phân tích kỹ năng.

**Slide 12 · Vấn đề 2: giá trị thiếu**

Vấn đề thứ hai là dữ liệu thiếu, và thiếu có lý do. Cột đội tuyển thiếu 96%, cầu thủ mượn 94,3%, thẻ trait 51,2%. Sáu chỉ số thẻ thiếu 11,1% vì thủ môn không có. Có 61 người không có CLB nên không có giải và lương. Mỗi trường hợp tụi em xử lý khác nhau: không điền bừa, để mô hình điền trong Pipeline, hoặc hiểu ô trống là không có nhãn. Cột release\_clause gần trùng với value, hệ số tương quan 0,995, nên bỏ. Nếu gọi dropna cho cả bảng thì gần như không còn ai, vì 100% dòng có ít nhất một ô trống.

**Slide 13 · Vấn đề 3: nhiều cột nhưng không nhiều thông tin**

Vấn đề thứ ba: nhìn có nhiều cột nhưng ít thông tin. 27 cột rating vị trí thực ra chỉ có 11 cột khác nhau, và chuỗi như “89+3” phải tách lấy số 89. Mỗi cầu thủ trung bình có 1,66 vị trí trong một ô, nên phải tách nhãn, lấy vị trí đầu làm vị trí chính. Danh tiếng mất cân bằng: 92,8% ở mức 1 và mức 5 chỉ có 8 người, nên câu 5 gộp mức 3 đến 5. Ngoài ra cột club\_position không dùng làm vị trí sở trường được vì 43,3% ghi là dự bị.

**Slide 14 · Vấn đề 4: lương sàn 500 euro**

Vấn đề thứ tư là lương sàn. Có 11,9% cầu thủ, tức 2.276 người, nhận đúng 500 euro. Trong số đó, 63,6% nằm ở 15 giải, những giải này chỉ chiếm 9,2% số cầu thủ. Ở các giải này lương gần như đồng đều, không phản ánh trình độ, nên mọi câu về lương đều được kiểm tra lại khi bỏ nhóm này.

**Slide 15 · Tương quan**

Về quan hệ giữa các biến: lương đi cùng trình độ, tương quan với overall là 0,60 ở thang gốc và 0,78 ở thang log. Hai chỉ số tăng tốc và chạy nước rút tương quan 0,87, tức tốc độ bị tính hai lần, điều này quan trọng với câu 2. Danh tiếng đi cùng overall với hệ số 0,47, nên so lương mà quên overall là so nhầm. Tương quan chỉ nói hai thứ hay đi cùng nhau, chưa nói cái này gây ra cái kia.

**Slide 16 · Vấn đề 5: tuổi và giá trị**

Vấn đề thứ năm: tương quan giữa tuổi và log giá trị chỉ 0,04, dễ kết luận tuổi không quan trọng. Nhưng nếu cố định overall từ 70 đến 74, cầu thủ 16 đến 20 tuổi có giá trị trung vị 4,5 triệu euro, còn nhóm 36 tuổi trở lên chỉ 0,375 triệu, chênh gấp khoảng 12 lần. Lý do là tuổi cao thường đi cùng overall cao nên hai tác động bù nhau. Vì vậy nhóm luôn so trong nhóm tương đồng.

**Slide 17 · Từ vấn đề đến quyết định**

Bảng này tóm tắt cách EDA dẫn dắt phần phân tích. Thủ môn khác cầu thủ sân thì tách riêng. Hiệu potential trừ overall giảm theo tuổi thì so với mức kỳ vọng theo tuổi. Hai chỉ số tốc độ trùng nhau thì thử công thức thứ hai. Lương lệch và có lương sàn thì dùng thang log và kiểm tra bỏ lương sàn. 27 cột vị trí thành 11 thì gộp cột trùng. Overall gây nhiễu danh tiếng và lương thì dùng hồi quy giữ cố định overall. Đây là chỗ vòng đời quay đầu: phát hiện ở chặng 2 thành yêu cầu bắt buộc ở chặng 4. Em xin chuyển lại cho Đức.

## Chặng 3 và đầu chặng 4 (Đức)

**Slide 18 · Chuyển chặng**

Chặng 3 là đặt câu hỏi. Một câu hỏi hay phải giúp ai đó quyết định được điều gì.

**Slide 19 · Sáu câu hỏi**

Tụi em chuyển sáu quyết định của HLV thành sáu câu hỏi nghiên cứu. Nên cử trinh sát đi xem ai thì thành câu 1, dùng Machine Learning. Mua ai cho lối pressing là câu 2. Bắt đầu Career Mode với CLB nào là câu 3. Cho ai ngồi ghế dự bị là câu 4. Có trả thêm tiền cho danh tiếng là câu 5. Tuyển nội hay ngoại là câu 6. Cột bên phải là các yêu cầu của đồ án mà mỗi câu đáp ứng, từ ghép dữ liệu, đổi dạng bảng, tạo biến mới, kiểm soát nhiễu, đo độ bất định tới kiểm tra độ bền.

**Slide 20 · Chuyển chặng**

Chặng 4 là phân tích. Mỗi câu hỏi đi qua một vòng gồm chuẩn bị, phương pháp, kết quả, thử phá và chốt.

## Câu 1: Săn ngọc U21 (Đức)

**Slide 21 · Đặt vấn đề**

Chủ tịch bảo mua Bellingham đi. HLV trả lời em tìm người sẽ giống Bellingham, lúc giá còn mềm. Câu hỏi là: trong các cầu thủ U21 cùng tuổi và overall, chỉ dựa vào chỉ số hiện tại, có sàng lọc được người có potential vượt kỳ vọng không? Người dùng là người chơi Career Mode, quyết định là nên xem ai trước.

**Slide 22 · Tạo nhãn**

Đầu tiên là định nghĩa “ngọc” mà không nhìn trước đáp án. Lọc U21 còn 3.500 người, rồi chia trước 2.800 dev và 700 test. Trên phần train, tụi em ước lượng potential kỳ vọng theo tuổi và overall, và gọi là ngọc những người vượt kỳ vọng nhiều nhất 10%, ngưỡng cuối là cộng 3,44 điểm. Ví dụ hai cậu 18 tuổi, overall 54, kỳ vọng khoảng 70: cậu A có 74 là ngọc, cậu B có 70 là bình thường. Chia trước là để tránh rò rỉ dữ liệu, vì nếu tính ngưỡng trên toàn bộ thì thông tin của tập test đã lọt vào lúc học.

**Slide 23 · Đặc trưng**

Tụi em giữ 51 đặc trưng là những gì người chơi nhìn thấy hôm nay: hồ sơ, 40 cột kỹ năng, và 4 cột phân loại. Loại 60 cột có thể ngầm lộ đáp án, như potential và mọi biến suy ra từ nó, giá trị, lương, phí giải phóng, danh tiếng, ID, tên, CLB. Cột số điền trung vị rồi chuẩn hóa, cột chữ điền giá trị hay gặp rồi one-hot, tất cả nằm trong Pipeline và chỉ học từ phần train của từng fold. 300 thủ môn thiếu sáu chỉ số thẻ được giữ lại và điền trong Pipeline.

**Slide 24 · Chọn mô hình**

Có ba ứng viên, thi năm vòng cross-validation trên tập dev. Baseline chỉ dùng tuổi và overall đạt AP 0,117. Logistic Regression 0,208. Random Forest 0,239, đoán ngẫu nhiên khoảng 0,101. Tụi em không dùng Accuracy vì ngọc chỉ chiếm khoảng 10%, một trinh sát luôn nói “không phải ngọc” vẫn đúng 90% mà không tìm ra ai. AP chấm xem người thật sự là ngọc có được xếp lên đầu danh sách không. Chọn xong Random Forest rồi mới mở tập test.

**Slide 25 · Kết quả trên tập test**

Tập test được mở đúng một lần, 700 cầu thủ trong đó có 72 ngọc. Ngẫu nhiên đạt AP 0,103, baseline 0,187, Logistic 0,232, Random Forest 0,223. Cả hai mô hình hơn ngẫu nhiên khoảng 2,2 lần nhưng hơn baseline hai biến không nhiều. Logistic nhỉnh hơn trên test, nhưng nhóm không đổi mô hình sau khi xem đề.

**Slide 26 · Danh sách trinh sát**

Về danh sách ứng viên: trong top 20 trúng 6 người, tức 30%, trong khi ngẫu nhiên chỉ khoảng 2 người. Top 50 trúng 15, top 70 trúng 19, phủ 26% số ngọc. Bảng ví dụ cho thấy cả trúng lẫn trượt: Bergström và van den Heuvel là ngọc thật, Dembélé hụt sát nút, Monlouis nhầm khá xa. Mô hình chỉ rút ngắn danh sách cần xem, việc đánh giá từng cầu thủ vẫn cần người làm.

**Slide 27 · Mô hình nhìn vào đâu**

Tụi em dùng permutation importance: xáo ngẫu nhiên một cột, mô hình giảm điểm càng nhiều thì càng phụ thuộc cột đó. Kết quả là league\_name vượt xa mọi kỹ năng, với mức giảm 0,069. Đầu danh sách phần lớn đá ở Premier League. Đây là thói quen mô hình học từ dữ liệu SoFIFA, không chứng minh đá giải Anh làm cầu thủ giỏi lên.

**Slide 28 · Phân tích lỗi**

Mô hình tìm ngọc 17 tuổi khá tốt, 60%, nhưng càng gần 21 tuổi càng khó, 20 tuổi chỉ 16%. Theo tuyến, tiền đạo và cánh tìm được 38%, tiền vệ giữa chỉ 12%. 51 trường hợp báo nhầm, chủ yếu là cầu thủ dự bị ở Premier League. 53 người bị bỏ sót, thường ở giải ít được chú ý, ví dụ D. Ovando ở Chile vượt kỳ vọng 6,87 điểm mà bị bỏ qua. Nên mô hình có thiên lệch về giải lớn và hay bỏ sót tiền vệ.

**Slide 29 · Chốt câu 1**

Trả lời câu 1: có, nhưng ở mức lọc sơ bộ. Top 20 trúng 30%, gấp gần 3 lần bốc thăm. Nên dùng làm danh sách rút gọn và tự xem thêm tiền vệ giữa và giải nhỏ. Đừng vội kết luận vì 14 trên 20 tên đầu không phải ngọc, và lợi thế so với baseline còn nhỏ. Giới hạn là nhãn dựa trên potential của game, chỉ một mùa, và tập test chỉ có 72 ca dương.

## Câu 2: Tuyển máy chạy pressing (Đức)

**Slide 30 · Đặt vấn đề**

Chủ tịch muốn đội áp sát như bầy ong, vậy phải tìm ong. Câu hỏi: khi so trong cùng vị trí, độ tuổi và overall, ai có hồ sơ phù hợp nhất với pressing? Quyết định là mua ai đúng tầm tiền.

**Slide 31 · Chỉ số pressing**

Đầu tiên bỏ thủ môn, còn 17.107 người. Tụi em chia nhóm theo vị trí, tuổi mỗi 5 năm và overall mỗi 5 điểm, giữ nhóm từ 10 người trở lên, được 248 nhóm với 16.301 cầu thủ, rồi lấy top 3 mỗi nhóm. Công thức chính là trung bình của thể lực, quyết liệt, tăng tốc và nước rút, nên tốc độ chiếm một nửa. Công thức phụ dùng thể lực, quyết liệt và tốc độ gộp, tốc độ chỉ còn một phần ba, để thử phá. Lý do chia nhóm là cầu thủ overall 62 chỉ nên so với người cùng tầm.

**Slide 32 · Theo vị trí**

Theo vị trí, các hậu vệ biên và hậu vệ chạy cánh dẫn đầu với khoảng 69 đến 70 điểm ở công thức chính. Khi giảm trọng số tốc độ, các cầu thủ cánh mất khoảng 3 đến 4 điểm, còn CDM và CB nhích lên.

**Slide 33 · Thử phá**

Đổi công thức thì bảng xếp hạng có thay đổi không? 75,1% người trong top 3, tức 586 trên 780, vẫn ở top 3. Độ lệch hạng trung vị là 4 bậc. Trong top 3, 33,6% có work rate phòng ngự High, so với 19,4% ở nhóm còn lại, dù work rate không dùng để tính. Tin được ở nhóm đầu bảng khá ổn định. Cần dè dặt vì cứ 4 người thì 1 người rớt khi đổi công thức, khoảng hai phần ba top 3 chỉ có work rate phòng ngự Medium hoặc Low, và thứ hạng giữa bảng xê dịch nhiều, tối đa 126 bậc.

**Slide 34 · Danh sách đi chợ**

Với đội muốn đá chính ngay, overall từ 78: F. Mendy hậu vệ trái điểm pressing 88,5, G. Montiel, Portu, De la Cruz, Iñaki Williams. Với nhóm trẻ từ 23 tuổi trở xuống, overall từ 72: A. Bah, D. James, F. Ortega, Renato Sanches, F. Valverde. Mẹo cho ví mỏng: Bah có điểm pressing gần bằng Mendy, nhưng giá trị trong game chỉ khoảng một phần năm.

**Slide 35 · Chốt câu 2**

Trả lời câu 2: lọc được ứng viên theo từng hạng cân, và ba phần tư vẫn trụ khi đổi công thức. Nên chọn người ở top 3 của cả hai công thức, lọc thêm work rate phòng ngự High và giá trị. Đừng vội kết luận điểm cao là pressing giỏi trong trận, vì đây là chỉ số tĩnh, không đo thời điểm áp sát hay số lần đoạt bóng. Em xin chuyển cho Tuấn.

## Câu 3: CLB nào xài tiền khéo (Tuấn)

**Slide 36 · Đặt vấn đề**

Kế toán báo quỹ lương tháng này, HLV bảo em chuyển sang CLB đá hay mà trả lương gọn. Câu hỏi: sau khi xét chất lượng đội hình, quân số và giải đấu, CLB nào chi quỹ lương thấp hơn hoặc cao hơn mức dự kiến? Quyết định là bắt đầu Career Mode với đội nào.

**Slide 37 · Chuẩn bị**

Bỏ 61 người không có CLB, còn 19.178 dòng. Gộp theo CLB được 701 CLB thuộc 55 giải. Tụi em giữ giải có tỷ lệ lương sàn không quá 10%, còn 545 CLB, rồi giữ giải có từ 5 CLB trở lên, còn 542 CLB ở 30 giải. Có bốn biến: chi phí là tổng lương, chất lượng là overall trung bình của 11 người cao nhất, quy mô là số cầu thủ, và bối cảnh là giải đấu. Giải có dưới 5 CLB bị bỏ vì khi chỉ có 1 đến 4 đội thì mặt bằng giải chính là mấy đội đó, không có gì để so.

**Slide 38 · Mô hình**

Mô hình hồi quy: log quỹ lương theo chất lượng top 11, quân số và hiệu ứng giải. R bình phương 0,941. Mỗi điểm top 11 đi kèm quỹ lương cao hơn 18,7%, mỗi cầu thủ thêm đi kèm khoảng 2,5%. Mô hình ước lượng quỹ lương thường thấy với chất lượng, quân số và giải tương ứng. Tỷ lệ bằng thực trả chia dự đoán, dưới 1 là thấp hơn dự kiến, trên 1 là cao hơn. Độ nhiễu khá rộng, từ khoảng −22% đến +28%, nên thứ hạng từng CLB chỉ là ước lượng thô.

**Slide 39 · Xếp hạng**

Nhóm chi thấp hơn dự kiến gồm Lecce 0,46 lần, Huddersfield, Puebla, Derby, Wigan, Ajax, Sevilla. Nhóm cao hơn dự kiến gồm Celtic 2,56 lần, Rangers, Cruz Azul, Guadalajara, Parma, Galatasaray, Real Madrid. Năm CLB đầu mỗi bên giữ được vị trí ở mọi cách kiểm tra. Lecce chi chưa tới một nửa mức dự kiến. Cả hai nhóm đều có CLB lớn: Ajax và Sevilla ở nhóm thấp, Real Madrid ở nhóm cao.

**Slide 40 · Thử phá**

Tụi em đổi cách đo hai lần: dùng chất lượng là trung bình cả đội, và dùng mọi giải có từ 5 CLB. Hệ số chất lượng dao động 17,8% đến 21,6%, khá vững. Nhưng danh sách thì nhạy hơn: 34 trên 55 CLB chi thấp và 36 trên 55 CLB chi cao trụ được ở mọi cách. Danh sách thay đổi tùy cách định nghĩa đội mạnh, là 11 người đá chính hay cả đội hình.

**Slide 41 · Chốt câu 3**

Trả lời câu 3: Lecce, Huddersfield, Puebla, Derby, Wigan dẫn đầu nhóm chi gọn một cách ổn định. Nên chọn đội trong nhóm 34 CLB trụ vững, hợp cho thử thách đội tốt, lương nhẹ. Đừng vội kết luận chi gọn là dư ngân sách chuyển nhượng. Giới hạn: 159 CLB không được xếp hạng, top 11 chưa cân vị trí, và chưa xét tuổi hay potential.

## Câu 4: Ghế dự bị có hạn (Tuấn)

**Slide 42 · Đặt vấn đề**

Trợ lý báo hậu vệ trái đau, tiền vệ treo giò, tiền đạo cảm cúm. HLV hỏi có ai đá được tất cả không. Câu hỏi: vị trí ghi sẵn có phải chỗ rating cao nhất không, và cầu thủ nào đá được nhiều vai trò mà tụt không quá 2 điểm? Đó là quyết định giữ ai trên ghế dự bị.

**Slide 43 · Đổi dạng bảng**

Bảng rating vị trí đang nằm ngang, nên tụi em xoay sang dọc. Tách chuỗi như “89+3” thành 89, xử lý 519.453 ô và không có lỗi. Bỏ cột trùng từ 27 xuống 11, bỏ thủ môn, còn 17.107 cầu thủ và 10 vai trò sân. Lệnh melt cho ra 171.070 dòng. Độ đa năng được đếm là số vai trò có rating cách điểm cao nhất của chính cầu thủ không quá k bằng 2. Toàn cảnh: trung bình 3,58 vai trò, 18,2% chỉ có đúng 1 vai trò, và 71,9% đổi sang vai tốt nhì mất không quá 1 điểm.

**Slide 44 · Khớp vị trí**

Vị trí ghi trên thẻ có phải chỗ đá hay nhất không? Với trung vệ là 91,6%, tiền đạo cánh trái 71,8%, nhưng tiền vệ trung 36,4% và CF chỉ 27,7%. Tính chung, 81,5% có ít nhất một vị trí được ghi đạt rating cao nhất. 18,5% còn lại, 3.158 người, có vai trò khác cao điểm hơn, nhưng chênh trung bình chỉ 1,26 điểm. Nên thẻ ghi là gần đúng.

**Slide 45 · Ai đa năng nhất**

Với k bằng 2, số vai trò trung bình cao nhất là CM 4,89, rồi CAM 4,56, LM 4,40. Trung vệ thấp nhất, 1,86. Tụi em thử đổi k thành 1 và 3 thì trung vệ vẫn đứng chót và đầu bảng vẫn là CM hoặc CAM. Trong nhóm overall từ 75, Marcos Alonso và A. Král đạt 10 trên 10 vai trò.

**Slide 46 · Tuổi và overall**

Độ đa năng giảm nhẹ theo tuổi, từ 3,72 ở nhóm 20 tuổi trở xuống xuống 3,21 ở nhóm từ 33 tuổi, và theo overall từ 3,73 xuống 3,46. Chênh dưới 0,6 vai trò, trong khi giữa CM và CB là khoảng 3. Khoảng tin cậy tính bằng bootstrap 2.000 lần. Đây là so sánh thô vì vị trí, tuổi và overall còn lẫn vào nhau.

**Slide 47 · Chốt câu 4**

Trả lời câu 4: cần người vá được nhiều chỗ thì tìm ở tuyến giữa, CM và CAM. Nên giữ 1 đến 2 tiền vệ đa năng trên ghế dự bị, và có trung vệ dự bị riêng vì 58,9% trung vệ chỉ đá được 1 vai trò. Đừng kết luận cầu thủ già kém đa năng chỉ vì tuổi. Giới hạn là rating tĩnh, chưa xét chân thuận và độ quen vị trí. Em xin chuyển cho Toàn.

## Câu 5: Thuế người nổi tiếng (Toàn)

**Slide 48 · Đặt vấn đề**

Người đại diện nói thân chủ tôi nổi tiếng nên lương phải khác. HLV hỏi khác bao nhiêu, em cần con số chứ không cần số follower. Câu hỏi: giữ cố định tuổi, vị trí, giải đấu và overall, cầu thủ danh tiếng quốc tế cao có lương cao hơn không?

**Slide 49 · Bài toán**

Nhìn thô thì nổi tiếng làm lương gấp hai chục lần. Nhóm danh tiếng mức 1 có lương trung vị 2.000 euro, mức 2 là 29.000, nhóm 3 trở lên là 73.000. Tức mức 2 cao hơn 765% và nhóm 3 trở lên cao hơn 2.064%, chưa điều chỉnh. Tụi em bỏ 61 người không có lương, còn 19.178, và gộp mức 3 đến 5 từ trước khi xem kết quả vì mức 5 chỉ có 8 người. Bảng cũng cho thấy người nổi tiếng giỏi hơn và lớn tuổi hơn, nên so thô là trộn lẫn nhiều ảnh hưởng.

**Slide 50 · Hồi quy**

Mô hình là log của một cộng lương, theo danh tiếng, tuổi, tuổi bình phương, overall dạng phân loại, vị trí và giải, sai số chuẩn HC3. Dạng phân loại cho mỗi mức overall một hệ số nền riêng, nên danh tiếng chỉ được so giữa các cầu thủ cùng mức overall. Kết quả: mức 2 cao hơn 8,1% và nhóm 3 trở lên cao hơn 20,2%, từ 765% và 2.064% xẹp xuống còn vậy.

**Slide 51 · Thử phá**

Đây là phần tụi em muốn nói thẳng. Bỏ lương 500 euro cho ra +15,9%, chỉ dùng giải ít lương sàn cũng +15,9%. Nhưng nếu đưa overall vào dạng bậc hai thì kết quả đổi dấu thành −29,1%. Lý do là đường cong bậc hai khớp kém ở overall từ 80 trở lên, đúng chỗ người nổi tiếng tụ tập. Dạng phân loại khớp tốt hơn, R bình phương hiệu chỉnh 0,908 so với 0,899, AIC thấp hơn khoảng 1.770. Tụi em chọn mô hình theo độ khớp, không theo kết quả mong muốn, và vẫn báo cáo cách làm cho kết quả ngược.

**Slide 52 · Chốt câu 5**

Trả lời câu 5: có phụ trội, dương và vừa phải, từ vài phần trăm đến khoảng 20%. Nên so giá giữa những người cùng overall trước, và chuẩn bị thêm một ít lương cho người nổi tiếng. Đừng nói danh tiếng gây ra lương cao, và độ lớn phụ thuộc cách đưa overall vào mô hình. Giới hạn: lương và danh tiếng là số trong game, chưa kiểm soát CLB, mức 5 chỉ có 8 người.

## Câu 6: Tây hay ta (Toàn)

**Slide 53 · Đặt vấn đề**

Chủ tịch bảo ngoại binh toàn đòi lương gấp đôi. HLV trả lời để em so họ trong cùng giải, cùng trình rồi mình cãi tiếp. Câu hỏi: trong cùng giải, cầu thủ ngoại có lương khác cầu thủ nội tương đương về tuổi, vị trí, overall không? Quyết định là có nên ngại tuyển ngoại.

**Slide 54 · Ghép dữ liệu**

Dữ liệu không có cột quốc gia của giải, nên tụi em tự tạo. Kiểm tra mã cờ và quốc tịch là quan hệ một-một, dựng bảng 55 giải với nước là cờ CLB phổ biến nhất, rồi left join. Trước và sau khi ghép đều là 19.239 dòng, không giải nào lệch khóa. Mẫu chính bỏ 61 người không CLB và 2 giải lẫn cờ, còn 18.130 người. Cầu thủ là nội nếu quốc tịch trùng nước của giải, ngược lại là ngoại, và trong mẫu chính 34,5% là ngoại. Có vài góc khó: A-League có một CLB New Zealand, MLS có một CLB Canada nên để riêng, và Anh, Scotland, xứ Wales, Bắc Ireland là bốn vùng riêng, sẽ thử gộp lại sau.

**Slide 55 · Kết quả chính**

Kết quả chính: so thô thì ngoại binh đắt hơn 113,4%, nhưng khi so cùng giải, tuổi, vị trí, overall thì chỉ +0,3%, khoảng tin cậy từ −1,2% đến +1,7%, p bằng 0,72. Mô hình cùng khung với câu 5, thay danh tiếng bằng nội hay ngoại, có hiệu ứng cố định theo giải. Phần lớn khoảng cách thô đến từ việc ngoại binh trong dữ liệu có overall cao hơn.

**Slide 56 · Thử phá**

Tụi em đổi bốn lựa chọn: bỏ lương sàn cho +1,2%, overall bậc hai +1,4%, gộp bốn vùng UK −0,4%, thêm giải lẫn cờ +0,3%. Mọi khoảng tin cậy đều cắt qua 0%, nên không có bằng chứng về chênh lệch có hệ thống ở mức gộp. Không thấy khác biệt không đồng nghĩa với bằng nhau, và nếu có chênh thì ở mức gộp cũng chỉ vài phần trăm.

**Slide 57 · Từng giải**

Nhưng trung bình đang che chuyện bên trong. Khi xem 26 giải có từ 100 ngoại và 100 nội, chênh lệch dao động từ −25% ở Liga MX đến +24% ở Scottish Premiership. 9 trên 26 giải có khoảng tin cậy không chứa 0. Ngoại binh rẻ hơn rõ ở Liga MX, giải Ả Rập Xê Út và Süper Lig, đắt hơn rõ ở 6 giải gồm Scottish Premiership, La Liga, Liga Portugal, English Championship. Đây là phân tích thăm dò, chưa kiểm tra nguyên nhân.

**Slide 58 · Chốt câu 6**

Trả lời câu 6: nhìn gộp thì gần như không chênh, nhìn từng giải thì có khác nhau. Nên so cùng overall trong đúng giải mình đá và kiểm tra giải cụ thể trước khi ký. Đừng nói giải nào cũng như nhau. Giới hạn: nội ngoại được suy từ quốc tịch và cờ CLB, và chưa kiểm soát CLB.

## Chặng 5: Tổng kết (Toàn, rồi Đức)

**Slide 59 · Chuyển chặng**

Chặng cuối là tổng kết: học được gì, còn gì chưa biết, và làm gì tiếp.

**Slide 60 · Cẩm nang HLV ví mỏng**

Tóm lại, theo cẩm nang này: muốn tìm ngọc U21 thì dùng mô hình lọc sơ bộ rồi tự xem, top 20 trúng 30% so với 10% ngẫu nhiên. Pressing thì chọn người top 3 ở cả hai công thức, 75,1% trụ vững. Đội khởi đầu lương nhẹ là Lecce, Huddersfield, Puebla, chỉ 0,46 đến 0,53 lần mức dự kiến. Ghế dự bị linh hoạt thì ưu tiên CM và CAM. Ký người nổi tiếng thì cộng thêm 8% đến 20%. Ký ngoại binh thì xét từng giải. Điều bất ngờ nhất với nhóm là khoảng cách lương nội ngoại +113% gần như biến mất khi so đúng người, đúng giải.

**Slide 61 · Nhìn lại quy trình**

Vòng đời Data Science đã giúp nhóm tránh được gì. Ghi rõ nguồn và bản chất mô phỏng để không đem lương game kết luận đời thật. Soi thủ môn, ô thiếu, lương sàn, cột trùng để tránh ngoại lệ giả và đếm vai trò ba lần. Gắn mỗi câu với người dùng và quyết định để không làm biểu đồ đẹp mà không ai cần. Chia dữ liệu trước, dùng Pipeline, kiểm soát nhiễu, thử độ bền để tránh điểm ảo và kết luận kiểu nổi tiếng thì lương cao hơn 2.064%. Và nói cả kết quả yếu lẫn giới hạn để người nghe không tin quá mức. Em xin chuyển cho Đức.

**Slide 62 · Giới hạn và hướng tiếp theo (Đức)**

Về giới hạn: dữ liệu là rating và lương do game gán, chỉ một mùa, không có thống kê trận đấu. Về phương pháp, đây là liên hệ chứ không phải nhân quả, mô hình ML còn yếu với AP khoảng 0,22, và một vài ngưỡng do nhóm chọn như từ 10 người, 10% lương sàn, từ 5 CLB. Nếu có thêm thời gian, tụi em sẽ ghép nhiều mùa FIFA từ 15 đến 22 theo sofifa\_id, chia train test theo cầu thủ, kiểm tra xem ngọc có thật sự tăng overall qua các mùa, và tìm lý do chênh nội ngoại giữa các giải.

**Slide 63 · Cảm ơn**

Nhóm em xin cảm ơn thầy cô và các bạn đã lắng nghe. Chủ tịch đã hài lòng, còn ví thì vẫn mỏng. Code và notebook ở trên GitHub, địa chỉ Hoaiduc195/fifa\_22\_players. Mời thầy cô và các bạn đặt câu hỏi.

**Slide 64 · Phụ lục**

Không cần đọc, chỉ dùng khi được hỏi về nguồn ảnh hoặc giấy phép: ảnh cầu thủ lấy từ Wikimedia Commons, giấy phép CC BY-SA 4.0, dữ liệu của Stefano Leone trên Kaggle, giấy phép CC0.

## Chuẩn bị cho phần hỏi đáp

**Vì sao không dùng accuracy ở câu 1?** Ngọc chỉ chiếm khoảng 10%, đoán “không phải ngọc” cho tất cả vẫn đúng 90% mà không tìm ra ai. AP đo việc người thật sự là ngọc có được xếp lên đầu danh sách không.

**Logistic cao hơn Random Forest trên test, sao không đổi mô hình?** Mô hình được chọn bằng cross-validation trên tập dev trước khi mở test. Đổi sau khi xem test là dùng tập test để chọn, làm kết quả không còn khách quan. Chênh lệch 0,232 và 0,223 cũng nhỏ, test chỉ có 72 ca dương.

**Mô hình yếu như vậy có đáng dùng không?** Đáng như một bộ lọc sơ bộ: top 20 trúng 30%, gấp gần 3 lần ngẫu nhiên, nhưng hơn baseline hai biến không nhiều, nên nhóm không khuyến nghị dùng thay trinh sát.

**Câu 5 đổi dấu khi đổi cách đưa overall vào mô hình thì tin kết quả nào?** Tin dạng phân loại vì khớp tốt hơn theo R bình phương hiệu chỉnh và AIC, nhưng nhóm vẫn báo cáo cả kết quả ngược. Kết luận an toàn là có phụ trội dương và độ lớn phụ thuộc cách mô hình hóa.

**Kết quả có áp dụng cho bóng đá thật không?** Không, vì rating và lương là do game gán, một mùa duy nhất, nên mọi kết luận chỉ đúng trong thế giới FIFA 22.
