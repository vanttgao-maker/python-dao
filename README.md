# python-dao

DAO Python tự viết bằng SQL thuần cho database **eshop**, không dùng thư viện ORM.
Chỉ dùng driver `mysql-connector-python` để kết nối MySQL.

## Mô hình cơ sở dữ liệu

- `users`: id, email, password, role
- `categories`: id, name, thumbnail
- `products`: id, name, description, price, quantity, view, category_id, created_at
- `orders`: id, code, status, user_id, created_at
- `order_items`: id, quantity, price, order_id, product_id

Quan hệ:

- Một `users` có nhiều `orders`
- Một `orders` có nhiều `order_items`
- Một `products` có nhiều `order_items`
- Một `categories` có nhiều `products`

## Cấu trúc project

```text
python-dao/
├── config.py          # thông tin kết nối MySQL
├── database.py        # tạo kết nối
├── models.py          # User, Category, Product, Order, OrderItem
├── schema.sql         # SQL tạo database và các bảng
├── main.py            # ví dụ thêm/đọc/sửa dữ liệu
├── requirements.txt
└── dao/
    ├── base_dao.py
    ├── user_dao.py
    ├── category_dao.py
    ├── product_dao.py
    ├── order_dao.py
    └── order_item_dao.py
```

Mỗi DAO đều có: `create`, `get_by_id`, `get_all`, `update`, `delete`.
Một số hàm phụ: `UserDAO.get_by_email`, `ProductDAO.get_by_category`,
`ProductDAO.search_by_name`, `OrderDAO.get_by_code`, `OrderDAO.get_by_user`,
`OrderItemDAO.get_by_order`.

## Cách chạy

1. Mở MySQL Workbench hoặc phpMyAdmin, chạy toàn bộ file `schema.sql`
   để tạo database `eshop`.
2. Mở `config.py`, sửa mật khẩu MySQL của bạn ở dòng `DB_PASSWORD`
   (nếu MySQL không có mật khẩu thì để trống).
3. Mở Terminal trong thư mục project, cài driver:

   ```bash
   pip install -r requirements.txt
   ```

4. Chạy ví dụ:

   ```bash
   python main.py
   ```

## Cách đẩy lên GitHub

Mở Terminal trong thư mục project rồi chạy:

```bash
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/vanttgao-maker/python-dao.git
git push -u origin main
```

Nếu đã chạy `git init` hoặc `git remote add origin` trước đó rồi mà báo lỗi
"already exists" thì bỏ qua dòng đó, chạy tiếp các dòng còn lại.
