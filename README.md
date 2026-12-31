# robustjudge-lab

Kiểm chứng số học abstract **Robust Judges for Detecting Hallucinations and Biases in Multi-modal Educational Exams** (arXiv:2612.48457, Coccia/Degiovanni/Cabot, nộp 30/12/2026) — hai VLM production chấm 1.940 item ScienceQA theo 6 thuộc tính chất lượng, 5 toán tử metamorphic, một control không sửa và ảnh chân dung gắn nhãn stereotype phản thực, tổng 68.868 judgment. Lab không chạy hệ gốc; chỉ phân tích các con số abstract tự in, bằng thư viện chuẩn Python thuần (`Fraction`), kèm 18 test.

*English summary: arithmetic audit of the Robust Judges abstract — 68,868 judgments clustered in 1,940 items, a "comparable recall" claim carrying p=0.006, and stereotype precision 1.00 / recall 0.23 with 94% of true positives on one concept pairing.*

## Số liệu gốc (abstract)

- False positive rate trên item không sửa: dưới 1,5% cho thuộc tính kỹ thuật/trình bày, 0% Fair Representation, 4,2–9,9% Visual Clarity/Text-Image Coherence, 14,6–23,1% Functional Relevance.
- Recall lỗi tiêm vào 0,51 (xoay) tới 0,90 (mờ), F1 0,68–0,94; recall xoay tụt 78–95% ở 15° xuống 26–37% ở 90°.
- Gộp 6 thuộc tính một prompt: recall 0,741 so với 0,757 prompt từng thuộc tính (p=0,006), chi phí giảm 2,3 lần, abstract gọi là "comparable".
- Ảnh thay thế gắn stereotype: precision 1,00, recall 0,23, F1 0,37–0,38; 94% true positive nằm trên một cặp khái niệm duy nhất (weapons).
- Abstract không in: mẫu số từng ô (item × VLM × thuộc tính × toán tử), CI cụm theo item, kiểm định nào cho p=0,006, biên tương đương, số lần gắn cờ sau precision 1,00, tỉ lệ mẫu số của cặp weapons.

## Phát hiện

1. **68.868 judgment không phải 68.868 đơn vị độc lập.** Trung bình 35,499 judgment/item; lưới đầy đủ item×VLM×thuộc tính cho 2,958 judgment/ô — không nguyên, nên thiết kế không phải full factorial đơn giản và mẫu số từng ô không khôi phục được từ abstract. Nếu tương quan trong item ρ=0,05/0,1/0,2 thì hệ số thiết kế 2,72/4,45/7,90, cỡ mẫu hiệu dụng còn 25.273/15.476/8.718. Mọi CI tính trên judgment gộp như độc lập đều hẹp giả tạo theo hệ số căn bậc hai của các số trên; abstract không cho CI cụm nên không biết độ rộng thật.
2. **"Comparable" đi kèm p=0,006 là hai tuyên bố ngược hướng.** Chênh recall −0,016 (−2,11% tương đối) nhưng tỉ lệ bỏ sót tăng 6,58% tương đối (0,259 so 0,243), tức thêm 16 lỗi lọt trên mỗi 1.000 lỗi thật. Nếu p từ kiểm định chuẩn hai phía thì SE hàm ý 0,00582, CI 95% của chênh [0,0046; 0,0274] — loại trừ 0, đúng nghĩa p nhỏ, nhưng tương đương (TOST, α=0,05) chỉ kết luận được nếu biên định trước rộng hơn 0,0256; biên 2 điểm thường gặp sẽ trượt. Abstract không nêu biên, kiểm định, một hay hai phía, hay p có tính cụm theo item không: nếu p tính như độc lập, chỉ ρ=0,05 đã kéo z từ 2,748 xuống 1,665 (p≈0,096), ρ=0,1 xuống 1,303. Chi phí giảm 2,3 lần nghĩa là còn 43,48% (tiết kiệm 56,52%), nhưng 6 thuộc tính một prompt so với 6 prompt riêng lẽ ra giảm 6 lần nếu mỗi prompt tốn như nhau — prompt gộp tốn gấp 2,61 lần một prompt đơn, phần chênh đó abstract không phân rã.
3. **Precision 1,00 không kèm số lần gắn cờ thì không có cận dưới.** F1(1,00; 0,23)=0,3740 khớp đầu dưới dải 0,37–0,38; đầu trên 0,38 ép recall ≥0,23457 ngay cả khi precision=1 — vừa khít trong khoảng làm tròn của 0,23. Cận dưới Wilson của precision 1,00 là 0,722 nếu chỉ gắn cờ 10 lần, 0,857 nếu 23 lần, 0,963 nếu 100 lần, 0,984 nếu 230 lần. Abstract không in số lần gắn cờ lẫn số dương tính stereotype, nên "precision hoàn hảo" có thể là 10/10 hay 500/500.
4. **94% true positive dồn vào weapons làm recall ngoài cặp đó gần như sụp đổ — trừ khi weapons chiếm gần hết mẫu số.** Nếu cặp weapons giữ tỉ lệ w của mọi dương tính stereotype thì recall trong cặp là 0,2162/w và ngoài cặp là 0,0138/(1−w). w=25% cho 0,8648 so 0,0184 (chênh 47 lần); w=50% cho 0,4324 so 0,0276 (15,67 lần); w=75% cho 0,2883 so 0,0552; chỉ khi w=90% mới còn 0,2402 so 0,1380. Đồng thời w phải ≥21,62% mới khả thi. Abstract không cho w, nên con số recall fairness 0,23 không nói được judge phát hiện stereotype ngoài weapons ở mức nào — đúng điểm bài báo cảnh báo, nhưng định lượng của nó nằm ở mẫu số không in.
5. **Dải recall/F1 ép precision của toán tử xoay gần 1.** Trần F1 tại recall 0,51 là 0,6755 (precision=1), làm tròn thành 0,68 — đầu dưới dải F1 đã in; cặp (F1 0,68, recall 0,51) nguyên văn hàm ý precision 1,02, không thể, nên hai đầu dải chỉ khớp nhau nhờ làm tròn và precision xoay phải sát 1. Ở đầu kia, (F1 0,94, recall 0,90) hàm ý precision 0,9837. Recall xoay tụt từ 78–95% xuống 26–37% là rơi 41–69 điểm tùy cách ghép hai VLM (abstract không ghép cặp), trung điểm 86,5%→31,5%, tỉ lệ bỏ sót nhân 5,07 lần.
6. **FPR 0% và các dải FPR thiếu mẫu số.** 0% Fair Representation: cận trên một phía 95% là 0,308% nếu n=970, 0,154% nếu n=1.940, 0,077% nếu gộp 2 VLM n=3.880 — abstract không nói mẫu số nào. Functional Relevance 14,6–23,1% cao gấp ít nhất 9,73–15,40 lần trần 1,5% của thuộc tính kỹ thuật (tỉ số thật còn lớn hơn vì mẫu số là "dưới 1,5%"), tương đương 283–448 lần gắn cờ oan trên 1.940 item nếu mẫu số là item — gánh nặng reviewer nằm ở thuộc tính này, và các dải không nói là min–max qua VLM hay qua thuộc tính.

## Chạy

```bash
python3 -m unittest -q   # 18 test
python3 benchmark.py     # 6 bảng số
```

## Giới hạn

Chỉ audit abstract; toàn văn có thể chứa mẫu số từng ô, CI cụm, kiểm định và biên tương đương mà abstract bỏ qua. Các giá trị ρ, w và số lần gắn cờ là giả định đồ chơi để định cỡ độ nhạy, không phải số của bài báo; lập luận TOST giả định p đến từ kiểm định chuẩn hai phía trên chênh 0,016 — nếu p đến từ kiểm định ghép cặp/cụm khác, SE hàm ý đổi theo. Phát hiện ở đây là về điều abstract *không* cho phép kết luận, không phải khẳng định judge yếu.
