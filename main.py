import bcrypt

def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
    return hashed.decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    plain_password_bytes = plain_password.encode("utf-8")
    hashed_password_bytes = hashed_password.encode("utf-8")
    return bcrypt.checkpw(plain_password_bytes, hashed_password_bytes)

password = "Rikkei@123"

hashed_password = hash_password(password)

print(hashed_password)
print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456", hashed_password))

"""
Câu hỏi bổ sung:
1. Vì sao không nên lưu mật khẩu trực tiếp vào database?
Vì nếu database bị lộ hoặc bị tấn công, kẻ xấu có thể nhìn thấy mật khẩu gốc của người dùng và sử dụng chúng để đăng nhập.
Băm mật khẩu giúp không lưu trực tiếp mật khẩu gốc trong database.

2. Vì sao cùng một mật khẩu nhưng hai lần băm có thể tạo ra hai chuỗi hash khác nhau?
Vì mỗi lần bcrypt hash mật khẩu sẽ tạo một Salt ngẫu nhiên mới.
Salt khác nhau làm cho kết quả hash khác nhau dù mật khẩu giống nhau.

3. Salt có tác dụng gì trong việc chống Rainbow Table?
Salt là một chuỗi dữ liệu ngẫu nhiên được thêm vào quá trình băm.
Nó khiến cùng một mật khẩu tạo ra các hash khác nhau và làm cho các bảng Rainbow Table có sẵn khó sử dụng để tìm ra mật khẩu.
"""