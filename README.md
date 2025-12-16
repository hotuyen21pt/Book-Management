# Book Management System

Hệ thống quản lý sách, tác giả và thể loại được xây dựng bằng FastAPI và Vanilla JavaScript.

## Tính năng

- **Quản lý Sách (Books)**: Thêm, sửa, xóa, tìm kiếm sách. Hỗ trợ gán tác giả và nhiều thể loại cho một cuốn sách.
- **Quản lý Tác giả (Authors)**: Quản lý thông tin tác giả.
- **Quản lý Thể loại (Categories)**: Phân loại sách theo thể loại.
- **Giao diện (UI)**: Giao diện web đơn giản, thân thiện, chạy trực tiếp trên browser mà không cần build step phức tạp (Vanilla JS).

## Yêu cầu hệ thống

- Python 3.8+
- Các thư viện trong `requirements.txt`

## Cài đặt và Chạy

1. **Cài đặt thư viện:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Chạy server phát triển:**
   ```bash
   uvicorn app.main:app --reload
   ```

3. **Sử dụng:**
   Truy cập trình duyệt tại địa chỉ: [http://localhost:8000/static/index.html](http://localhost:8000/static/index.html)

   *(Lưu ý: API docs có sẵn tại [http://localhost:8000/docs](http://localhost:8000/docs))*

## Cấu trúc thư mục

```text
Project/
├── alembic/                # Quản lý migration cho database
├── app/
│   ├── api/                
│   │   ├── endpoint/       # Định nghĩa các API Routes (Points)
│   │   │   ├── author.py   # API Tác giả
│   │   │   ├── book.py     # API Sách
│   │   │   └── category.py # API Thể loại
│   │   └── deps.py         # Dependencies (vd: db session)
│   ├── core/               # Cấu hình hệ thống (Settings)
│   ├── db/                 # Cấu hình kết nối Database
│   ├── models/             # Định nghĩa Database Models (SQLAlchemy)
│   ├── notebooks/          # Jupyter notebooks
│   ├── schemas/            # Định nghĩa Data Schemas (Pydantic)
│   ├── static/             # Frontend (HTML/CSS/JS)
│   │   ├── css/            # File styles
│   │   ├── js/             # File logic JavaScript
│   │   │   ├── api.js      # Wrapper gọi API
│   │   │   ├── authors.js  # Logic trang tác giả
│   │   │   ├── books.js    # Logic trang sách
│   │   │   └── categories.js # Logic trang thể loại
│   │   ├── authors.html    # UI Tác giả
│   │   ├── books.html      # UI Sách
│   │   ├── categories.html # UI Thể loại
│   │   └── index.html      # Trang chủ Dashboard
│   └── main.py             # File khởi chạy ứng dụng (Entry point)
├── alembic.ini             # Cấu hình Alembic
├── docker-compose.yml      # Cấu hình Docker Compose
├── dockerfile              # File build Docker
└── requirements.txt        # Danh sách thư viện Python
```
