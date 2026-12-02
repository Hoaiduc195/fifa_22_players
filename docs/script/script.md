# Kịch bản thuyết trình: Làm HLV ví mỏng thì phải biết số

CSC17104 · FIFA 22 Career Mode · Dương Hoài Đức, Nguyễn Đình Tuấn, Dương Danh Toàn

**Thời lượng:** khoảng 15 phút cho 29 slide (slide 30 là phụ lục, không đọc). Trung bình 30 giây mỗi slide; slide bìa và slide giới thiệu câu hỏi nói nhanh hơn, slide kết quả nói chậm hơn. Kịch bản viết theo lối nói, các bạn đọc thử rồi sửa lại cho đúng giọng của mình.

**Phân công người nói:**

| Người nói | Slide | Nội dung | Thời gian gợi ý |
| :--- | :--- | :--- | :--- |
| Đức | 1–3 | Mở đầu, thu thập dữ liệu | 1 phút 15 |
| Tuấn | 4–8 | Khám phá dữ liệu, đặt câu hỏi | 2 phút 45 |
| Đức | 9–15 | Câu 1 (ML), câu 2 | 4 phút |
| Tuấn | 16–21 | Câu 3, câu 4 | 3 phút |
| Toàn | 22–28 | Câu 5, câu 6, tổng kết | 3 phút 30 |
| Đức | 29 | Cảm ơn, mời hỏi đáp | 15 giây |

**Mẹo:** ở slide kết quả, đọc con số to nhất trước rồi dừng một nhịp để người nghe nhìn. Mọi số liệu dưới đây khớp với output đã lưu trong 6 notebook; nếu chạy lại notebook mà số thay đổi thì sửa cả slide lẫn kịch bản.

## Mở đầu (Đức)

**Slide 1 · Trang bìa**

Dạ em chào thầy cô và các bạn. Nhóm em gồm Đức, Tuấn và Toàn. Đề tài là “Làm HLV ví mỏng thì phải biết số”: tụi em dùng dữ liệu 19.239 cầu thủ trong FIFA 22 Career Mode để đi hết một vòng đời Data Science, từ thu thập, khám phá, đặt câu hỏi đến phân tích và tổng kết.

**Slide 2 · Ba người, sáu câu hỏi**

Nhóm có sáu câu hỏi, mỗi người hai câu. Em làm câu săn cầu thủ trẻ bằng Machine Learning và câu tìm cầu thủ hợp lối đá pressing. Tuấn làm câu quỹ lương CLB và câu độ đa năng vị trí. Toàn làm hai câu về lương: danh tiếng và ngoại binh. Phần thu thập và khám phá dữ liệu là việc chung của cả nhóm.

**Slide 3 · Dữ liệu từ đâu ra?**

Bộ dữ liệu có 19.239 cầu thủ, 110 cột, giấy phép CC0 nên được dùng tự do. Nguồn là bộ FIFA 22 Complete Player Dataset của Stefano Leone trên Kaggle, được cào từ SoFIFA lúc game ra mắt, tháng 9 đến 10 năm 2021. Một lưu ý quan trọng: mọi con số ở đây do game gán, không phải thống kê hay hợp đồng thật, nên kết luận của tụi em chỉ đúng trong thế giới FIFA 22. Em xin chuyển cho Tuấn.

## Khám phá dữ liệu và đặt câu hỏi (Tuấn)

**Slide 4 · Báo cáo kiểm tra chất lượng dữ liệu**

Trước khi phân tích, tụi em kiểm tra chất lượng dữ liệu theo bảy hạng mục. Ba hạng mục đạt: khóa sofifa\_id không trùng không thiếu, không có dòng trùng, giá trị đều hợp lệ. Bốn hạng mục cần xử lý: 27 trên 110 cột có ô thiếu; có ngoại lệ nhưng đều là giá trị thật, như Messi 93 điểm hay Miura 54 tuổi; 27 cột vị trí dạng chuỗi “89+3” mà chỉ có 11 cột khác nhau; và vài tên giải, nhãn không thống nhất. Tổng kết: không có lỗi nhập liệu, không xóa dòng nào.

**Slide 5 · Insight 1: thủ môn là một quần thể khác hẳn**

Insight đầu tiên: thủ môn khác hẳn cầu thủ sân. Khi tìm ngoại lệ ở chỉ số thể lực, có 1.068 dòng bị đánh dấu thì 1.066 là thủ môn. Và 2.132 thủ môn cũng chính là những người thiếu sáu chỉ số thẻ như pace, tức 11,1% dữ liệu. Vậy ô thiếu không ngẫu nhiên, nó thiếu vì vai trò. Quyết định: tách thủ môn khỏi cầu thủ sân, ngoại lệ chỉ đánh dấu chứ không xóa.

**Slide 6 · Insight 2: lương lệch mạnh và bị giải đấu kéo xuống sàn**

Insight thứ hai là lương. Lương trung bình 9.018 euro nhưng trung vị chỉ 3.000 euro, tức lệch phải rất mạnh. Có 11,9% cầu thủ nhận đúng mức sàn 500 euro, và 63,6% số người này dồn ở 15 giải, trong khi các giải đó chỉ có 9,2% cầu thủ. Nghĩa là mức lương phụ thuộc nhiều vào giải đấu. Quyết định: phân tích lương trên thang log, so trong cùng giải, và chạy lại khi bỏ nhóm lương sàn.

**Slide 7 · Insight 3: so thô dễ nhầm, phải so cùng overall**

Insight thứ ba đi theo hai bước. Bước một, bên trái: overall đi cùng nhiều thứ. Tương quan với log lương là 0,78, với danh tiếng 0,47, và với tuổi 0,46. Nghĩa là nhóm nào giỏi hơn thì lương và danh tiếng cũng cao hơn, nên nếu so thô hai nhóm thì dễ bị lẫn trình độ vào. Bước hai, bên phải là một ví dụ: tuổi và giá trị. So thô thì tương quan chỉ 0,04, nhìn như không liên quan. Nhưng khi chỉ so cầu thủ cùng overall 70 đến 74 thì giá trị trung vị giảm dần: 4,5 triệu euro ở nhóm 16 đến 20 tuổi, 2,1 triệu ở nhóm 27 đến 30, và chỉ 375 nghìn ở nhóm từ 36 tuổi. Lý do con số thô gần 0 là người lớn tuổi thường có overall cao hơn, như bước một cho thấy, nên khi gộp chung hai chiều bù nhau. Quyết định xuyên suốt cả bài: so cầu thủ cùng overall, cùng tuổi, cùng giải trước khi kết luận.

**Slide 8 · Sáu quyết định của HLV thành sáu câu hỏi**

Từ đó, tụi em biến sáu quyết định của một HLV thành sáu câu hỏi. Cử trinh sát xem ai thành câu U21 nào vượt kỳ vọng potential, câu này dùng Machine Learning. Mua ai cho pressing, chọn CLB nào, ai ngồi dự bị, có trả thêm cho ngôi sao không, và tuyển nội hay ngoại. Em xin chuyển lại cho Đức.

## Câu 1: Săn ngọc U21 (Đức)

**Slide 9 · Đặt vấn đề**

Chủ tịch bảo mua Bellingham đi. HLV trả lời: em tìm người sẽ giống Bellingham, lúc giá còn mềm. Câu hỏi là: chỉ từ chỉ số hiện tại, có lọc được cầu thủ U21 có potential vượt kỳ vọng không?

**Slide 10 · Chuẩn bị: định nghĩa “ngọc” không nhìn trộm đáp án**

Lọc U21 được 3.500 cầu thủ, chia ngay 2.800 cho tập dev và 700 cho tập test. Trên phần train, em fit hồi quy potential theo tuổi và overall để có mức kỳ vọng, rồi gọi 10% người vượt kỳ vọng nhiều nhất là “ngọc”; chỉ học từ phần train để tránh rò rỉ dữ liệu. Mô hình dùng 51 đặc trưng hiện tại trong Pipeline, loại các cột có thể lộ đáp án như potential, giá trị, lương, danh tiếng, cùng ID và CLB.

**Slide 11 · Kết quả**

Vì ngọc chỉ chiếm khoảng 10%, đoán “không phải ngọc” cho tất cả đã đúng 90%, nên tụi em dùng Average Precision thay cho accuracy. Mô hình Random Forest, chọn bằng cross-validation trên tập dev, đạt AP 0,223 trên tập test, trong khi đoán ngẫu nhiên là 0,103. Nếu lấy 20 người mô hình xếp đầu thì có 6 người đúng là ngọc, còn chọn ngẫu nhiên chỉ trúng khoảng 2.

**Slide 12 · Chốt câu 1**

Trả lời câu 1: có thể, nhưng mô hình chỉ giúp rút gọn danh sách cần xem, chưa thay được việc tự đánh giá. AP gấp khoảng 2,2 lần ngẫu nhiên, nhưng chỉ hơn baseline dùng tuổi và overall một chút, 0,223 so với 0,187. Nên xem trước 20 đến 50 cầu thủ mô hình xếp đầu rồi tự đánh giá. Hạn chế: mô hình hay chọn nhầm cầu thủ dự bị ở Premier League, bỏ sót giải nhỏ, và dựa vào giải đấu nhiều hơn năng lực riêng.

## Câu 2: Tuyển máy chạy pressing (Đức)

**Slide 13 · Câu hỏi và tiền xử lý**

Câu 2. Chủ tịch muốn đội áp sát như bầy ong, mà ví thì mỏng. Câu hỏi: so trong cùng vị trí, tuổi và overall, ai hợp lối đá pressing nhất? Điểm pressing là trung bình bốn chỉ số: thể lực, quyết liệt, tăng tốc và nước rút. Tiền xử lý: bỏ thủ môn còn 17.107 người, chia nhóm theo vị trí, tuổi mỗi 5 năm và overall mỗi 5 điểm, giữ nhóm từ 10 người, được 248 nhóm với 16.301 cầu thủ, rồi lấy top 3 mỗi nhóm.

**Slide 14 · Kết quả**

Theo vị trí, hậu vệ biên và hậu vệ chạy cánh dẫn đầu, khoảng 70 điểm, trung vệ thấp nhất với 62. Bảng dưới là vài gợi ý mua. F. Mendy có điểm pressing 88,5 nhưng giá 43,5 triệu euro. A. Bah điểm 87,75, gần bằng Mendy, mà giá chỉ 8,5 triệu, khoảng một phần năm, rất hợp ví mỏng. F. Valverde là lựa chọn trẻ với 84,75 điểm.

**Slide 15 · Kiểm tra và chốt**

Vì hai chỉ số tốc độ trùng nhau khá nhiều, tụi em thử công thức phụ: thể lực, quyết liệt và tốc độ gộp chung, chia 3, để tốc độ chỉ còn một phần ba trọng số. Kết quả: 75,1%, tức 586 trên 780 người top 3 vẫn ở top 3, và thứ hạng trong nhóm chỉ lệch trung vị 4 bậc. Thêm nữa, 33,6% người top 3 có work rate phòng ngự High, so với 19,4% ở nhóm còn lại. Chốt: lọc được ứng viên trong từng nhóm, nên chọn người top 3 ở cả hai công thức. Cẩn thận vì đây là chỉ số tĩnh, không đo pressing trong trận thật. Em xin chuyển cho Tuấn.

## Câu 3: CLB nào xài tiền khéo (Tuấn)

**Slide 16 · Câu hỏi và tiền xử lý**

Câu 3. Kế toán báo quỹ lương căng rồi, HLV phải chọn CLB để bắt đầu. Câu hỏi: cùng chất lượng, quân số và giải đấu, CLB nào chi lương thấp hơn hay cao hơn dự kiến? Tiền xử lý: bỏ 61 người không có CLB, gộp theo CLB được 701 CLB ở 55 giải. Giữ các giải có không quá 10% cầu thủ nhận lương sàn, rồi giữ giải có từ 5 CLB, còn 542 CLB ở 30 giải. Mỗi CLB có ba biến mới: quỹ lương, overall trung bình của 11 người giỏi nhất, và quân số.

**Slide 17 · Kết quả**

Tụi em hồi quy log quỹ lương theo chất lượng top 11, quân số và giải đấu. Mô hình giải thích tốt, R bình phương 0,94, và mỗi điểm chất lượng top 11 đi kèm quỹ lương cao hơn 18,7%. Lấy quỹ lương thực tế chia cho mức dự kiến: Lecce chỉ 0,46 lần, tức chi chưa tới một nửa, còn Celtic 2,56 lần. Biểu đồ là 10 CLB lệch nhiều nhất mỗi phía.

**Slide 18 · Kiểm tra và chốt**

Tụi em đổi cách đo hai lần: tính chất lượng bằng trung bình cả đội, và dùng mọi giải có từ 5 CLB. Mỗi điểm chất lượng vẫn đi kèm quỹ lương cao hơn từ 17,8% đến 21,6%. Nhóm chi gọn thì giữ được 62% khi đổi sang trung bình cả đội và 91% khi dùng mọi giải. Chốt: 34 trên 55 CLB chi gọn trụ được ở mọi cách đo, dẫn đầu là Lecce, Huddersfield và Puebla. Cẩn thận: độ nhiễu khoảng −22% đến +28%, nên thứ hạng từng CLB chỉ là ước lượng thô.

## Câu 4: Ghế dự bị có hạn (Tuấn)

**Slide 19 · Câu hỏi và tiền xử lý**

Câu 4. Trợ lý báo hậu vệ trái đau, tiền vệ treo giò, vậy ai vào thay? Câu hỏi: ai đá được nhiều vai trò mà tụt không quá 2 điểm? Độ đa năng là số vai trò có rating cách vai trò tốt nhất của chính cầu thủ không quá 2 điểm. Tiền xử lý: tách chuỗi như “89+3” thành 89 trên 519.453 ô, không lỗi; bỏ cột trùng từ 27 xuống 11; bỏ thủ môn còn 17.107 người với 10 vai trò sân; rồi melt từ bảng ngang sang dọc được 171.070 dòng.

**Slide 20 · Kết quả**

Trung bình mỗi cầu thủ đá được 3,58 vai trò, nhưng 18,2% chỉ đá được đúng một vai. Theo vị trí, tiền vệ trung tâm đa năng nhất với 4,89 vai trò, trung vệ kém nhất với 1,86. Vị trí ghi trên thẻ thường đúng: 81,5% cầu thủ có vị trí trên thẻ trùng vai tốt nhất, khớp nhất ở trung vệ 91,6%, kém nhất ở CF chỉ 27,7%.

**Slide 21 · Kiểm tra và chốt**

Tụi em đổi ngưỡng từ 2 điểm sang 1 và 3 điểm. Ngưỡng nào thì CM và CAM cũng dẫn đầu và trung vệ vẫn đứng chót. Chốt: cần người vá đâu cũng được thì tìm ở tuyến giữa, CM và CAM, và luôn có trung vệ dự bị riêng. Tuổi và overall chỉ làm chênh dưới 0,6 vai trò, nên đừng loại cầu thủ lớn tuổi chỉ vì tuổi. Em xin chuyển cho Toàn.

## Câu 5: Thuế người nổi tiếng (Toàn)

**Slide 22 · Câu hỏi và tiền xử lý**

Câu 5. Người đại diện nói thân chủ tôi nổi tiếng nên lương phải cao hơn. Câu hỏi: cùng tuổi, vị trí, giải và overall, danh tiếng cao có lương cao hơn không? Cái bẫy là nhóm danh tiếng từ mức 3 có lương trung vị 73.000 euro so với 2.000 euro, nhưng overall cũng là 82 so với 65. Tiền xử lý: bỏ 61 người không lương, gộp mức 3 đến 5 vì mức 5 chỉ có 8 người, và việc gộp này được quyết định trước khi xem kết quả; lương lấy log, rồi hồi quy OLS giữ cố định tuổi, overall, vị trí và giải, với sai số chuẩn HC3.

**Slide 23 · Kết quả**

Cách làm là hồi quy tuyến tính OLS, như dòng công thức trên slide: biến cần giải thích là log của 1 cộng lương; biến quan tâm là nhóm danh tiếng; các biến kiểm soát là tuổi, tuổi bình phương, overall dạng phân loại tức mỗi mức overall một biến giả, vị trí và giải; sai số chuẩn HC3. Hệ số của mỗi nhóm danh tiếng đổi ra phần trăm bằng e mũ hệ số trừ 1. So thô, danh tiếng mức 2 có lương cao hơn mức 1 tới 765%, nhóm từ mức 3 cao hơn 2.064%. Khi so đúng người cùng overall, cùng tuổi, vị trí, giải, con số xẹp còn 8,1% và 20,2%, khoảng tin cậy 95% của nhóm từ mức 3 là từ 13,2% đến 27,6%. Nghĩa là phần lớn chênh lệch thô đến từ việc người nổi tiếng vốn có overall cao hơn.

**Slide 24 · Kiểm tra và chốt**

Đây là phần tụi em muốn nói thẳng. Bỏ lương sàn hay chỉ dùng giải ít lương sàn thì kết quả vẫn dương, khoảng 16%. Nhưng nếu đưa overall vào dạng đường cong bậc hai thì kết quả đổi dấu thành −29,1%. Tụi em vẫn chọn mô hình chính vì nó khớp dữ liệu tốt hơn, R bình phương hiệu chỉnh 0,908 so với 0,899, và vẫn báo cáo cách làm cho kết quả ngược. Chốt: có phụ trội dương và vừa phải, từ vài phần trăm đến khoảng 20%.

## Câu 6: Tây hay ta (Toàn)

**Slide 25 · Câu hỏi và tiền xử lý**

Câu 6. Chủ tịch hỏi ngoại binh có đòi lương gấp đôi không. Câu hỏi: trong cùng giải, ngoại binh có lương khác nội binh tương đương không? Dữ liệu không có quốc gia của giải nên tụi em tự dựng: kiểm tra mã cờ và quốc tịch là quan hệ một-một, lấy cờ CLB phổ biến nhất làm nước của giải, rồi left join, trước và sau vẫn 19.239 dòng. Mẫu chính bỏ người không CLB và 2 giải lẫn cờ, còn 18.130 người, 34,5% là ngoại binh.

**Slide 26 · Kết quả**

Cách làm giống câu 5: hồi quy OLS log của 1 cộng lương theo biến ngoại binh, kiểm soát tuổi, tuổi bình phương, overall dạng phân loại, vị trí và giải, sai số chuẩn HC3. So thô, ngoại binh có lương cao hơn 113,4%, đúng là gần gấp đôi. Nhưng khi so cùng giải, tuổi, vị trí, overall thì chỉ còn 0,3%, khoảng tin cậy từ −1,2% đến +1,7%. Chênh lệch thô chủ yếu do ngoại binh có overall cao hơn. Biểu đồ bên phải là bốn cách kiểm tra, và khoảng tin cậy của cả bốn đều cắt qua 0.

**Slide 27 · Từng giải và chốt**

Nhưng con số gộp che đi khác biệt giữa các giải. Xét 26 giải có ít nhất 100 ngoại và 100 nội thì chênh lệch trải từ −25% ở Liga MX, nơi ngoại binh rẻ hơn, đến +24% ở Scotland, nơi ngoại binh đắt hơn. Có 9 trên 26 giải có khác biệt rõ. Chốt: nhìn gộp thì gần như không chênh, nhưng khi ký ngoại binh cần xét đúng giải mình đá.

## Tổng kết (Toàn)

**Slide 28 · Cẩm nang HLV ví mỏng và giới hạn**

Tóm lại thành một cẩm nang. Tìm ngọc U21: dùng mô hình lọc rồi tự xem. Pressing: chọn người top 3 ở cả hai công thức. CLB lương nhẹ: Lecce, Huddersfield. Dự bị linh hoạt: ưu tiên CM, CAM. Ký ngôi sao: trả thêm có chừng mực, 8 đến 20%. Ký ngoại binh: xét theo từng giải. Về giới hạn: số liệu do game gán, chỉ một mùa, tụi em chỉ thấy các yếu tố đi kèm nhau, chưa biết vì sao, và mô hình ML còn yếu. Hướng tiếp là ghép dữ liệu FIFA 15 đến 22 để kiểm tra “ngọc” có thật sự lên trình không. Em xin chuyển cho Đức.

## Kết thúc (Đức)

**Slide 29 · Cảm ơn**

Nhóm em xin cảm ơn thầy cô và các bạn đã lắng nghe. Chủ tịch đã hài lòng, còn ví thì vẫn mỏng. Code và notebook ở trên GitHub. Mời thầy cô và các bạn đặt câu hỏi.

**Slide 30 · Phụ lục**

Không đọc. Chỉ mở khi được hỏi về nguồn ảnh hoặc giấy phép: ảnh cầu thủ lấy từ Wikimedia Commons (CC BY-SA), ảnh thủ môn từ Unsplash, dữ liệu của Stefano Leone trên Kaggle (CC0).

## Chuẩn bị cho phần hỏi đáp

**Vì sao không dùng accuracy ở câu 1?** Ngọc chỉ chiếm khoảng 10%, đoán “không phải ngọc” cho tất cả đã đúng 90% mà không tìm ra ai. AP đo việc người thật sự là ngọc có được xếp lên đầu danh sách không.

**Logistic Regression đạt AP 0,232 trên test, cao hơn Random Forest 0,223, sao không đổi mô hình?** Mô hình được chọn bằng cross-validation trên tập dev trước khi mở tập test. Đổi sau khi xem test là dùng tập test để chọn mô hình, làm kết quả không còn khách quan. Chênh lệch cũng nhỏ, và tập test chỉ có 72 ca dương.

**Làm sao tránh rò rỉ dữ liệu ở câu 1?** Chia dev và test trước; mức kỳ vọng potential và ngưỡng 10% (cuối cùng là +3,44 điểm) chỉ fit trên phần train; impute, scale, one-hot nằm trong Pipeline nên chỉ học từ phần train của từng fold; các cột suy ra từ potential như giá trị, lương bị loại.

**Mô hình yếu như vậy có đáng dùng không?** Đáng như một bộ lọc ban đầu: top 20 trúng 30%, gấp khoảng 3 lần chọn ngẫu nhiên. Nhưng nó hơn baseline hai biến không nhiều, nên nhóm không khuyến nghị dùng thay việc tự đánh giá.

**Câu 5 đổi dấu khi đổi cách đưa overall vào mô hình thì tin kết quả nào?** Tin dạng phân loại vì khớp tốt hơn theo R bình phương hiệu chỉnh, nhưng nhóm vẫn báo cáo cả kết quả ngược. Kết luận an toàn là có phụ trội dương và độ lớn phụ thuộc cách mô hình hóa.

**Vì sao câu 6 bỏ A-League và MLS?** Hai giải này có CLB khác nước (Wellington Phoenix của New Zealand, Toronto FC của Canada) nên không gán được một quốc gia duy nhất. Thêm lại hai giải này ở phần kiểm tra thì kết quả vẫn +0,3%.

**Kết quả có áp dụng cho bóng đá thật không?** Không, vì rating và lương là do game gán, chỉ một mùa, nên mọi kết luận chỉ đúng trong thế giới FIFA 22.
