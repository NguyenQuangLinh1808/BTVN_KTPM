# Pub/Sub demo
## Cài đặt và chạy

Chạy RabbitMQ (tài khoản `linh`, mật khẩu `linh`) và cài thư viện:

```cmd
docker run -d --name rabbit -p 5672:5672 -p 15672:15672 -e RABBITMQ_DEFAULT_USER=linh -e RABBITMQ_DEFAULT_PASS=linh rabbitmq:4-management
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Mỗi chương trình chạy trong một cửa sổ riêng, sau đó gửi một đăng ký:

```cmd
python email_svc.py
python hoc_phi.py
python tkb.py
python thong_ke.py
python dang_ky.py 24020201 INT3105_5 3
```

## Trả lời câu hỏi

### 1. Đăng ký 1 môn: email, học phí, thời khóa biểu có đều nhận được thông báo không?

Đăng ký 1 môn cả email, học phí và thời khóa biểu đều nhận được thông báo

![Câu 1 – ảnh 1](images/q1_1.png)

![Câu 1 – ảnh 2](images/q1_2.png)

![Câu 1 – ảnh 3](images/q1_3.png)

![Câu 1 – ảnh 4](images/q1_4.png)

### 2. Nếu cả 3 chương trình cùng đọc một hàng đợi thì chuyện gì xảy ra? Vì sao?

Mỗi thông báo chỉ đến được một chương trình, vì RabbitMQ chia lần lượt các thông báo cho từng chương trình, không gửi bản sao, gây ra sự thiếu sót. Ví dụ, gửi 1 thông báo môn học A thì email sẽ nhận được, còn học phí và thời khóa biểu không nhận được -> email ghi nhận thông báo nhưng học phí môn A không được cộng và thời khóa biểu không có môn A

![Câu 2 – ảnh 1](images/q2_1.png)

![Câu 2 – ảnh 2](images/q2_2.png)

![Câu 2 – ảnh 3](images/q2_3.png)

![Câu 2 – ảnh 4](images/q2_4.png)

Học phí nhận được thông báo vì được bật lên trước email

### 3. Tắt học phí, đăng ký 5 môn rồi bật lại: học phí có nhận đủ 5 không? Nếu mất thì sửa thế nào?

Tắt học phí, đăng ký 5 môn rồi bật lại thì học phí không nhận đủ 5 thông báo do học phí dùng hàng đợi tạm nên khi tắt học phí thì hàng đợi bị xóa, không còn nhận được thông báo

![Câu 3 – ảnh 1](images/q3_1.png)

![Câu 3 – ảnh 2](images/q3_2.png)

Sửa: tạo hàng đợi cố định cho học phí, khi học phí tắt thì thông báo vẫn nằm trong hàng đợi, khi bật lại sẽ nhận được thông báo.

Kết quả sau khi sửa: tắt học phí và bật lại vẫn nhận được đủ thông báo

![Câu 3 – ảnh 5](images/q3_5.png)

![Câu 3 – ảnh 6](images/q3_6.png)

![Câu 3 – ảnh 7](images/q3_7.png)

### 4. Muốn thêm chương trình thống kê sĩ số từng môn, có phải sửa chương trình đăng ký không?

Không phải sửa chương trình đăng ký. Chỉ cần viết thêm chương trình thống kê, tự tạo hàng đợi riêng và gắn vào exchange dang-ky.

Thống kê nhận được thông báo và đếm sĩ số từng môn

![Câu 4 – ảnh 2](images/q4_2.png)

![Câu 4 – ảnh 3](images/q4_3.png)

### 5. Một thông báo bị gửi 2 lần: học phí có bị cộng 2 lần không? Sửa thế nào?

Có, học phí bị cộng 2 lần. Do học phí cứ nhận thông báo là cộng tiền, không kiểm tra thông báo đó đã xử lý chưa nên gửi lại cùng một thông báo sẽ bị cộng 2 lần.

Trước khi sửa: gửi 1 thông báo rồi gửi lại đúng thông báo đó, học phí cộng 2 lần

![Câu 5 – ảnh 1](images/q5_1.png)

![Câu 5 – ảnh 2](images/q5_2.png)

Cách sửa: mỗi thông báo có mã riêng (ma_tb), học phí lưu lại các mã đã xử lý, gặp lại mã cũ thì bỏ qua không cộng tiền nhưng vẫn ack để thông báo không bị gửi lại.

Sau khi sửa: gửi lại cùng thông báo thì học phí bỏ qua, tổng vẫn 1,500,000 đ

![Câu 5 – ảnh 5](images/q5_5.png)

![Câu 5 – ảnh 6](images/q5_6.png)
