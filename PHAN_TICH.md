# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output

| Hàm              | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                                                                              | Trả về trong các bẫy |
| ----------------- | ---------------------------- | -------------------------------------------------------------------------------------------------- | ------------------------ |
| `digits_value`  | text str                     | Trả về số nguyên đã được chuyển đổi                                                    | Trả về None            |
| `parse_amount`  | text str                     | Trả về số nguyên tiền đã được loại bỏ chữ đ , dấu chấm cx đã được lôaij bỏ | Trả về None            |
| `total_amounts` | texts str                    | Tổng tiền hợp lệ , số dòng không hợp lệ0                                                  | Trả về list rồng      |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi         | digits_value                            | total_amounts                                 |
| ----------------- | --------------------------------------- | --------------------------------------------- |
| Cơ sở           | if digit == "" trả về None            | if texts = [] return (0,0)                    |
| Phần ghép       | return prefix_val * 10 + last_val       | return (current_val+ rest_total, rest_errors) |
| Tiến về cơ sở | prefix_val = digits_values(digits[:-1]) | total_amount(texts[1;])                       |

## 3. Chạy tay digits_value("305"); None được truyền lên thế nào

Tầng 1 digits_value(305) không rỗng ký tự cuói là 5 call đến đến digits_value('30') giá trị cuói cùng là 0 , call tiếp đến digits_value('3') giá trị cuói cùng là 3 call đến cơ sở digits("") gọi lần lượt từ 3  xòn dùng công thức như sau 3*10 + 0 là bằng 30 , trả về tầng 1 sẽ bằng 30 +5 = 305 , trả về none khi mà có một ký tự đặc biệt ở trong chuỗi khác số 

## 4. Các bước của parse_amount

bước đầu ta dùng strip() để liaij bỏ khjoangr trắng 2 đầu

bước tiếp theo ta sử dụng split để cắt các phần tử ra theo dấu . , sau đó ta lấy ra phần tử đầu với giá trị luôn <= 3 và >= 1 , điều kiện các phần còn lại sẽ mặc định = 3 phần tử .sau khi làm gọn ta gọi hàm digit_value và truyển chuỗi số gốc vào để chuyênt thanyhf số nguyên 

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

để bỏ chữ cuối cùng dừng slicing cắt từ [-1] lấy vị trí đầu đầu ra ta cần dùng là [0]

## 6. Độ phức tạp

Độ phức tạp của hàm digit_values() là o(n)

Độ phức tạp cuaer total_amount là o(n*d) với d là chữ số / dòng
