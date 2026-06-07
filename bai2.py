# code
import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def parse_product(product):
    """
    Chuyển chuỗi sản phẩm thành các thuộc tính.

    Args:
        product (str): Chuỗi sản phẩm.

    Returns:
        tuple | None
    """
    try:
        product_id, name, price, rating = product.split("-")
        return product_id, name, price, rating

    except ValueError:
        product_id = product.split("-")[0]
        print(f"Bỏ qua sản phẩm {product_id} do sai cấu trúc dữ liệu")
        return None


def display_labels():
    """
    Hiển thị tem nhãn sản phẩm.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = (
        "Mã: {id} | "
        "Tên: {name} | "
        "Giá: {price} VND | "
        "Rating: {rating}*"
    )

    for product in product_list:
        data = parse_product(product)

        if data is None:
            continue

        product_id, name, price, rating = data

        if not price.isdigit():
            print(f"Bỏ qua sản phẩm {product_id} do giá không hợp lệ")
            continue

        info = {
            "id": f"{product_id:<10}",
            "name": f"{name:<20}",
            "price": f"{int(price):,}",
            "rating": rating
        }

        print(template.format_map(info))


def sort_key(product):
    """
    Tạo khóa sắp xếp.

    Returns:
        tuple
    """
    data = parse_product(product)

    if data is None:
        return (float("inf"), float("inf"))

    product_id, name, price, rating = data

    try:
        if not price.isdigit():
            raise ValueError

        return (-float(rating), int(price))

    except ValueError:
        print(f"Bỏ qua sản phẩm {product_id} do dữ liệu không hợp lệ")
        return (float("inf"), float("inf"))


def sort_products():
    """
    Sắp xếp sản phẩm theo rating giảm dần,
    giá tăng dần.
    """
    product_list.sort(key=sort_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")

    for index, product in enumerate(product_list, start=1):
        print(f"{index:>2}. {product}")


def calculate_total_value():
    """
    Tính tổng giá trị kho bằng reduce.

    Returns:
        int
    """
    prices = []

    for product in product_list:
        data = parse_product(product)

        if data is None:
            continue

        product_id, name, price, rating = data

        if price.isdigit():
            prices.append(int(price))
        else:
            print(f"Bỏ qua sản phẩm {product_id} do giá không hợp lệ")

    if not prices:
        return 0

    return functools.reduce(
        lambda acc, item: acc + item,
        prices
    )


def display_menu():
    """
    Hiển thị menu.
    """
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")


def main():
    """
    Chương trình chính.
    """
    while True:
        display_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            display_labels()

        elif choice == "2":
            sort_products()

        elif choice == "3":
            total = calculate_total_value()

            print("\n--- TỔNG GIÁ TRỊ KHO ---")
            print(
                f"Tổng giá trị các mặt hàng hiện tại là: "
                f"{total:,.0f} VND"
            )

        elif choice == "4":
            print("Hệ thống đã đóng.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()