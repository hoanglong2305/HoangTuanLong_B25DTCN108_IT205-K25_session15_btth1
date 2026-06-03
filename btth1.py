# biến global: inventory_stock, total_revenue
# biến local: raw_input, stock_input, quantity, price, choice,....

inventory_stock = 100
total_revenue = 0.0

def get_valid_int(user_input):
    if user_input.isdigit():
        val = int(user_input)
        if val > 0:
            return val
    return -1


def get_valid_float(user_input):
    cleaned_input = user_input.replace('.', '', 1)
    if cleaned_input.isdigit():
        val = float(user_input)
        if val > 0:
            return val
    return -1

def add_stock():
    global inventory_stock
    print('--- NHẬP HÀNG ---')

    raw_input = input('Nhập số lượng sản phẩm muốn thêm: ').strip()
    stock_input = get_valid_int(raw_input)

    if stock_input == -1:
        print('Lỗi: Dữ liệu nhập vào phải là số nguyên lớn hơn 0!')
        return

    inventory_stock += stock_input
    print(f'Đã nhập thành công {stock_input} sản phẩm.')
    print(f'Tồn kho hiện tại: {inventory_stock}')

def calculate_final_price(quantity, price):
    subtotal = quantity * price
    discount = 0.0

    if subtotal >= 1000:
        discount = subtotal * 0.10

    vat = (subtotal - discount) * 0.08
    final_total = subtotal - discount + vat

    print('-> Hóa đơn chi tiết:')
    print(f'Số lượng: {quantity} | Đơn giá: ${float(price)}')
    print(f'Tạm tính: ${float(subtotal)}')
    print(f'Giảm giá (10%): ${float(discount)}')
    print(f'Thuế VAT (8%): ${float(vat)}')
    print(f'Tổng thanh toán: ${float(final_total)}')

    return final_total

def process_sale(quantity):
    global inventory_stock
    if quantity > inventory_stock:
        print(f'LỖI: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}')
        return False
    return True

def sell_product():
    global inventory_stock, total_revenue
    print('--- BÁN HÀNG ---')

    raw_qty = input('Nhập số lượng mua: ').strip()
    qty_sell = get_valid_int(raw_qty)

    raw_price = input('Nhập đơn giá ($): ').strip()
    price_product = get_valid_float(raw_price)

    if qty_sell == -1 or price_product == -1.0:
        print('Lỗi: Dữ liệu nhập vào không hợp lệ hoặc phải lớn hơn 0!')
        return

    if process_sale(qty_sell):
        final_bill = calculate_final_price(qty_sell, price_product)

        inventory_stock -= qty_sell
        total_revenue += final_bill
        print('Đã bán thành công!')

def print_report():
    print('--- BÁO CÁO KINH DOANH ---')
    print(f'Tồn kho hiện tại: {inventory_stock} sản phẩm')
    print(f'Tổng doanh thu: ${total_revenue:.1f}')

while True:
    print('========== TECHSTORE MANAGEMENT SYSTEM ==========')
    print('1. Nhập thêm hàng vào kho')
    print('2. Bán hàng (Tính toán hóa đơn)')
    print('3. Xem báo cáo tổng quan')
    print('4. Thoát chương trình')
    print('=================================================')

    choice = input('Chọn chức năng (1-4): ').strip()

    match choice:
        case '1':
            add_stock()
        case '2':
            sell_product()
        case '3':
            print_report()
        case '4':
            print('Kết thúc chương trình')
            break
        case _:
            print('Không hợp lệ. Vui lòng nhập lại!')