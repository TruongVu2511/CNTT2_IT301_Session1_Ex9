PHÂN TÍCH BÀI 09 – THỐNG KÊ KHUNG GIỜ ĐẶT HÀNG

1. Phân tích Input/Output
Hàm parse_hour(text)

- Input: text là chuỗi thời gian có dạng "HH:MM".
- Output:
  - Trả về số nguyên từ 0 đến 23 nếu chuỗi hợp lệ.
  - Trả về None nếu chuỗi sai định dạng hoặc giờ, phút nằm ngoài phạm vi cho phép.

Ví dụ:
- "20:15" trả về 20.
- " 09:05 " trả về 9.
- "24:10", "07:60", "9:05", "" trả về None.

Hàm count_by_hour(times)

- Input: times là danh sách các chuỗi thời gian đặt hàng.
- Output: Một bộ gồm:
  - List có đúng 24 số nguyên, mỗi ô tương ứng với một giờ.
  - Số dòng không hợp lệ.

Dòng hợp lệ sẽ làm tăng ô đếm tương ứng. Dòng không hợp lệ sẽ không được đếm và làm tăng số dòng lỗi.

Hàm peak_hour_message(times)

- Input: Danh sách các chuỗi thời gian đặt hàng.
- Output: Chuỗi thông báo gồm giờ có nhiều đơn nhất, số đơn và số dòng lỗi.
- Nếu có nhiều giờ bằng số đơn cao nhất thì chọn giờ sớm hơn.
- Nếu không có đơn hợp lệ thì trả về thông báo chưa có đơn hàng hợp lệ.

2. Thiết kế giải pháp

Sử dụng một list gồm 24 ô đếm. Mỗi ô đại diện cho một giờ trong ngày, từ 0 đến 23.

Khi duyệt từng thời điểm:
- Nếu thời điểm hợp lệ, lấy giờ và tăng ô đếm tương ứng lên 1.
- Nếu thời điểm không hợp lệ, tăng biến đếm dòng lỗi lên 1.

Không cần lưu lại từng đơn vì chương trình chỉ cần biết số lượng đơn của từng giờ, không cần biết thông tin riêng của từng đơn.

Các ô đếm khác 0 trong ví dụ

Với danh sách thử:

["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "20:59", "07:60", "9:05"]

Kết quả:
- Giờ 9: 1 đơn.
- Giờ 13: 1 đơn.
- Giờ 20: 3 đơn.
- Giờ 21: 1 đơn.
- Các giờ còn lại: 0 đơn.
- Số dòng lỗi: 3.

3. Các bước kiểm tra trong parse_hour

Thứ tự kiểm tra:

1. Dùng strip() để xóa khoảng trắng ở hai đầu chuỗi.
2. Kiểm tra chuỗi có đúng 5 ký tự không.
3. Kiểm tra ký tự thứ ba có phải dấu : không.
4. Kiểm tra hai ký tự giờ và hai ký tự phút có phải chữ số không.
5. Chuyển phần giờ và phút sang số nguyên bằng int().
6. Kiểm tra giờ nằm trong khoảng 0 đến 23.
7. Kiểm tra phút nằm trong khoảng 0 đến 59.
8. Nếu tất cả điều kiện đều đúng thì trả về giờ, ngược lại trả về None.

Phải kiểm tra độ dài và dấu : trước khi gọi int() để tránh chuyển đổi sai phần chuỗi hoặc gây lỗi khi chuỗi không có đủ ký tự hay sai định dạng.

4. Mã giả của peak_hour_message

```text
Bắt đầu
    Gọi count_by_hour để lấy 24 ô đếm và số dòng lỗi

    Nếu tổng số đơn trong 24 ô bằng 0
        Trả về thông báo chưa có đơn hợp lệ

    Đặt giờ cao điểm ban đầu là 0
    Đặt số đơn lớn nhất ban đầu bằng ô đếm giờ 0

    Duyệt các giờ từ 1 đến 23
        Nếu số đơn của giờ hiện tại lớn hơn số đơn lớn nhất
            Cập nhật số đơn lớn nhất
            Cập nhật giờ cao điểm

    Trả về thông báo giờ cao điểm và số dòng lỗi
Kết thúc
```

Chương trình duyệt giờ từ 0 đến 23 và chỉ cập nhật khi số đơn lớn hơn số đơn lớn nhất. Vì vậy, nếu hai giờ có số đơn bằng nhau thì giờ sớm hơn được giữ lại.

5. Mở rộng: Tìm khung giờ vắng nhất

Có thể bổ sung một biến để lưu số đơn ít nhất và một biến để lưu giờ vắng nhất.

Chỉ xét những giờ có ít nhất một đơn, tức là bỏ qua các ô có giá trị bằng 0. Duyệt 24 ô đếm để tìm giờ có số đơn nhỏ nhất.

Độ phức tạp không thay đổi vì chỉ duyệt thêm tối đa 24 ô. Thời gian vẫn là O(n), bộ nhớ phụ vẫn là O(1).

6. Độ phức tạp

Gọi n là số dòng thời gian đầu vào.

  - parse_hour(text):
  - Thời gian: O(1), vì chỉ kiểm tra một chuỗi có độ dài cố định.
  - Bộ nhớ phụ: O(1).

  - count_by_hour(times)`:
  - Thời gian: O(n), vì duyệt danh sách một lần.
  - Bộ nhớ phụ: O(1), vì chỉ sử dụng list có đúng 24 ô và một biến đếm lỗi.

  - peak_hour_message(times):
  - Thời gian: O(n), vì gọi count_by_hour để duyệt n dòng, sau đó duyệt thêm 24 ô.
  - Bộ nhớ phụ: O(1), vì không lưu từng đơn và chỉ sử dụng 24 ô đếm.

So sánh với cách lưu giờ rồi sắp xếp

Cách lưu tất cả giờ vào list cần bộ nhớ O(n). Sau đó sắp xếp danh sách thường cần thời gian O(n log n).

Cách dùng 24 ô đếm chỉ cần duyệt dữ liệu một lần, có thời gian O(n) và bộ nhớ phụ O(1). Vì vậy, cách 24 ô đếm phù hợp hơn khi có hàng trăm nghìn đơn hàng.