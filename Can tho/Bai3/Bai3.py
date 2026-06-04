

import re

def camel_to_snake(camel_str):
    # Sử dụng biểu thức chính quy để tìm các chữ cái viết hoa trong chuỗi
    pattern = re.compile(r'(?^)(?=[A-Z])')
    
    # Sử dụng hàm sub() để thay thế các chữ cái viết hoa bằng "_chữ_cái_viết_thường"
    snake_str = re.sub(pattern, '_', camel_str).lower()
    
    return snake_str

# Ví dụ sử dụng hàm camel_to_snake()
camel_case_string = "CamelCaseExample"
snake_case_string = camel_to_snake(camel_case_string)
print(snake_case_string)  # Kết quả: "camel_case_example"

