from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def list_books_low_stock():
    flag = True
    low_stock_book = []
    for index, book in enumerate(books):
        try:
            if book["quantity"] < 0:
                continue
            elif book["quantity"] <= 5:
                flag = False
                low_stock_book.append(book)
        except KeyError:
            continue
    if flag:
        return {
                "message": "Không có sách nào sắp hết hàng",
                "data": []
            }
    return  {
                "message": "Danh sách sách sắp hết hàng",
                "data": low_stock_book
            }

print(list_books_low_stock())

# Phần 1: Phân tích Input/Output
# 1. Input của bài toán

# Input gồm:

# Request HTTP:
# GET /books/low-stock
# Danh sách sách:
# books = [
#     {"id": 1, "title": "Python Basic", "quantity": 12},
#     {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
#     {"id": 3, "title": "Clean Code", "quantity": 5},
#     {"id": 4, "title": "Database Design", "quantity": 0},
#     {"id": 5, "title": "Web API Design", "quantity": 20}
# ]

# API không nhận:

# Path Parameter
# Query Parameter
# Request Body
# 2. Output mong muốn

# API trả về JSON gồm:

# message: Thông báo kết quả.
# data: Danh sách sách sắp hết hàng.

# Ví dụ:

# {
#     "message": "Danh sách sách sắp hết hàng",
#     "data": [
#         {
#             "id": 2,
#             "title": "FastAPI Beginner",
#             "quantity": 3
#         },
#         {
#             "id": 3,
#             "title": "Clean Code",
#             "quantity": 5
#         },
#         {
#             "id": 4,
#             "title": "Database Design",
#             "quantity": 0
#         }
#     ]
# }

# Nếu không có sách nào:

# {
#     "message": "Không có sách nào sắp hết hàng",
#     "data": []
# }
# 3. Điều kiện xác định sách sắp hết hàng

# Một quyển sách được xem là sắp hết hàng khi:

# quantity <= 5

# Ngoài ra cần xử lý dữ liệu lỗi:

# Thiếu trường quantity → bỏ qua.
# quantity < 0 → dữ liệu không hợp lệ, bỏ qua.
# Phần 2: Đề xuất 2 giải pháp
# Giải pháp 1: Dùng vòng lặp for

# Ý tưởng:

# Khởi tạo danh sách rỗng.
# Duyệt từng sách.
# Kiểm tra dữ liệu hợp lệ.
# Nếu đạt điều kiện thì thêm vào danh sách kết quả.

# Ví dụ:

# result = []

# for book in books:
#     if "quantity" not in book:
#         continue

#     if book["quantity"] < 0:
#         continue

#     if book["quantity"] <= 5:
#         result.append(book)
# Ưu điểm
# Dễ đọc.
# Dễ thêm điều kiện.
# Phù hợp với người mới học.
# Dễ debug.
# Nhược điểm
# Viết dài hơn.
# Giải pháp 2: Dùng List Comprehension

# Ý tưởng:

# result = [
#     book
#     for book in books
#     if "quantity" in book
#     and book["quantity"] >= 0
#     and book["quantity"] <= 5
# ]
# Ưu điểm
# Ngắn gọn.
# Hiệu quả.
# Pythonic.
# Nhược điểm
# Khi có nhiều điều kiện sẽ khó đọc.
# Khó debug.
# Khó mở rộng nếu nghiệp vụ phức tạp.
# Phần 3: So sánh và lựa chọn
# Tiêu chí	Vòng lặp for    |	List Comprehension
# Độ dễ hiểu	rất cao	|    bình thường
# Độ ngắn gọn	bình thường  |	rất cao
# Dễ xử lý bẫy dữ liệu	rất cao  |	bình thường
# Dễ bảo trì	rất cao  |	cao
# Lựa chọn

# Chọn giải pháp dùng vòng lặp for.

# Lý do
# Có nhiều điều kiện kiểm tra (quantity tồn tại, quantity >= 0, quantity <= 5).
# Dễ bổ sung quy tắc nghiệp vụ trong tương lai.
# Dễ đọc và dễ bảo trì hơn, đặc biệt đối với các dự án lớn.
# Phần 4: Thiết kế các bước xử lý
# Khởi tạo ứng dụng FastAPI.
# Khai báo danh sách books.
# Tạo endpoint:
# GET /books/low-stock
# Khởi tạo danh sách kết quả rỗng.
# Duyệt từng sách trong books.
# Nếu thiếu trường quantity thì bỏ qua.
# Nếu quantity < 0 thì bỏ qua.
# Nếu quantity <= 5 thì thêm sách vào danh sách kết quả.
# Sau khi duyệt xong:

# Nếu danh sách rỗng thì trả về:

# {
#     "message": "Không có sách nào sắp hết hàng",
#     "data": []
# }

# Ngược lại trả về:

# {
#     "message": "Danh sách sách sắp hết hàng",
#     "data": result
# }