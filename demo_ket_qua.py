"""Chạy demo DAO và ghi kết quả ra file ket_qua_demo.txt.

Cách chạy (ở thư mục gốc của project, cùng cấp với main.py):
    python demo_ket_qua.py
    notepad ket_qua_demo.txt
"""

from datetime import datetime
from decimal import Decimal
from pathlib import Path

from config import DB_CONFIG
from dao import CategoryDAO, OrderDAO, OrderItemDAO, ProductDAO, UserDAO
from models import Category, Order, OrderItem, Product, User


def money(value):
    return f"{int(value):,}".replace(",", ".") + " VND"


def main():
    now = datetime.now()
    stamp = now.strftime("%Y%m%d%H%M%S")

    user_dao = UserDAO()
    category_dao = CategoryDAO()
    product_dao = ProductDAO()
    order_dao = OrderDAO()
    order_item_dao = OrderItemDAO()

    # 1. Tạo dữ liệu (INSERT). Dùng mốc thời gian để không trùng email/mã đơn
    # khi chạy lại nhiều lần.
    category = Category(name=f"Điện thoại {stamp}", thumbnail=None)
    category_dao.create(category)

    product = Product(
        name="iPhone 15",
        description="Bản demo",
        price=Decimal("22990000"),
        quantity=10,
        view=0,
        category_id=category.id,
    )
    product_dao.create(product)
    product = product_dao.get_by_id(product.id)

    user = User(
        email=f"demo-{stamp}@example.com",
        password="123456",
        role="user",
    )
    user_dao.create(user)

    order = Order(code=f"ORD-{stamp}", status="pending", user_id=user.id)
    order_dao.create(order)
    order = order_dao.get_by_id(order.id)

    item = OrderItem(
        quantity=2,
        price=product.price,
        order_id=order.id,
        product_id=product.id,
    )
    order_item_dao.create(item)

    # 2. Truy vấn dữ liệu (SELECT)
    found_user = user_dao.get_by_email(user.email)
    products_in_category = product_dao.get_by_category(category.id)
    products_by_name = product_dao.search_by_name("iPhone")
    orders_of_user = order_dao.get_by_user(user.id)
    items_of_order = order_item_dao.get_by_order(order.id)

    # 3. Cập nhật dữ liệu (UPDATE): giảm giá sản phẩm
    insert_price = product.price
    product.price = Decimal("21990000")
    product_dao.update(product)
    updated_product = product_dao.get_by_id(product.id)

    lines = []
    lines.append(f"KẾT QUẢ DEMO DAO - DATABASE {DB_CONFIG['database']}")
    lines.append(f"Thời gian chạy: {now.strftime('%d/%m/%Y %H:%M:%S')}")
    lines.append("")
    lines.append("=" * 70)
    lines.append("1. TẠO DỮ LIỆU (INSERT)")
    lines.append("=" * 70)
    lines.append(
        f"- Danh mục #{category.id}: {category.name} "
        f"(thumbnail: {category.thumbnail or 'không có'})"
    )
    lines.append(f"- Sản phẩm #{product.id}: {product.name}")
    lines.append(
        f"    Giá: {money(insert_price)} | Tồn kho: {product.quantity} | "
        f"Lượt xem: {product.view} | Danh mục: #{product.category_id}"
    )
    lines.append(
        f"    Mô tả: {product.description} | Ngày tạo: {product.created_at}"
    )
    lines.append(f"- User #{user.id}: {user.email} (role: {user.role})")
    lines.append(
        f"- Đơn hàng #{order.id}: mã {order.code} | Trạng thái: {order.status} | "
        f"User: #{order.user_id} | Ngày tạo: {order.created_at}"
    )
    lines.append(
        f"- Chi tiết đơn #{item.id}: sản phẩm #{item.product_id} | "
        f"Số lượng: {item.quantity} | Đơn giá: {money(item.price)} | "
        f"Thành tiền: {money(item.price * item.quantity)}"
    )
    lines.append("")
    lines.append("=" * 70)
    lines.append("2. TRUY VẤN DỮ LIỆU (SELECT)")
    lines.append("=" * 70)
    lines.append("Tìm user theo email:")
    lines.append(f"- User #{found_user.id}: {found_user.email} (role: {found_user.role})")
    lines.append("Sản phẩm theo danh mục:")
    for p in products_in_category:
        lines.append(f"- Sản phẩm #{p.id}: {p.name}")
        lines.append(
            f"    Giá: {money(p.price)} | Tồn kho: {p.quantity} | "
            f"Lượt xem: {p.view} | Danh mục: #{p.category_id}"
        )
        lines.append(f"    Mô tả: {p.description} | Ngày tạo: {p.created_at}")
    lines.append("Tìm sản phẩm chứa 'iPhone':")
    for p in products_by_name:
        lines.append(f"- Sản phẩm #{p.id}: {p.name} | Giá: {money(p.price)}")
    lines.append("Đơn hàng của user:")
    for o in orders_of_user:
        lines.append(
            f"- Đơn hàng #{o.id}: mã {o.code} | Trạng thái: {o.status} | "
            f"Ngày tạo: {o.created_at}"
        )
    lines.append("Chi tiết của đơn hàng:")
    for i in items_of_order:
        lines.append(
            f"- Chi tiết #{i.id}: sản phẩm #{i.product_id} | "
            f"Số lượng: {i.quantity} | Đơn giá: {money(i.price)} | "
            f"Thành tiền: {money(i.price * i.quantity)}"
        )
    lines.append("")
    lines.append("=" * 70)
    lines.append("3. CẬP NHẬT DỮ LIỆU (UPDATE)")
    lines.append("=" * 70)
    lines.append(
        f"- Sản phẩm #{updated_product.id}: {updated_product.name} | "
        f"Giá mới: {money(updated_product.price)}"
    )
    lines.append("")

    output = Path(__file__).with_name("ket_qua_demo.txt")
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"Đã tạo file: {output}")


if __name__ == "__main__":
    main()
