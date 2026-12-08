"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""


DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""
    if digits == '':
        return None
    last_char = digits[-1]
    if last_char not in DIGITS:
        return None
    last_val = DIGITS.index(last_char)

    if len(digits) == 1:
        return last_val

    prefix_val = digits_value(digits[:-1])

    if prefix_val is None:
        return None
    return prefix_val*10+last_val


def parse_amount(text):
    """Số tiền (số nguyên) từ chuỗi người dùng nhập, ví dụ " 1.234.567đ " thành 1234567; không hợp lệ trả về None."""
    cleared_text = text.strip()
    if cleared_text == '':
        return None
    
    if cleared_text[-1] == 'đ':
        cleared_text = cleared_text[:-1].strip()
        if cleared_text == '':
            return None
        
    part = cleared_text.split('.')

    if len(part[0]) < 1 or len(part[0]) > 3:
        return None
    
    for p in part[1:]:
        if len(p) != 3:
            return None 
        
    raw_digit = ''.join(part)
    return digits_value(raw_digit)
        


def total_amounts(texts):
    """Bộ (tổng các số tiền hợp lệ, số dòng không hợp lệ) của list chuỗi texts."""
    if texts == []:
        return (0,0)
    first = parse_amount(texts[0])
    rest_total,rest_error = total_amounts(texts[1:])

    if first is None :
        return (rest_total,rest_error + 1)
    return (rest_total + first, rest_error)
    


if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
