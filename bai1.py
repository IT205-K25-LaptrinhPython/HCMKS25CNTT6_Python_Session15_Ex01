# Biến Toàn Cục (Global Variables): Gồm inventory_stock và total_revenue. Các biến này được khởi tạo ở đầu chương 
# trình và tồn tại trong suốt quá trình chạy. Bất kỳ hàm nào muốn thay đổi giá trị của chúng (như add_stock hay process_sale) 
# đều phải gọi từ khóa global để chương trình hiểu rằng ta đang cập nhật dữ liệu gốc thay vì tạo ra một biến cục bộ mới.

# Biến Cục Bộ (Local Variables): Gồm các biến tham số (amount, quantity, price) và các biến tính toán bên trong 
# hàm (discount, vat, total_temp, final_total, choice, add_quantity). Chúng chỉ được sinh ra khi hàm/khối lệnh 
# hoạt động và sẽ bị xóa khỏi bộ nhớ ngay khi hàm kết thúc. Điều này giúp bộ nhớ được tối ưu và tránh xung đột tên biến.


inventory_stock = 100
total_revenue = 0.0

def menu():
    print("========== TECHSTORE MANAGEMENT SYSTEM ==========")
    print("1. Nhập thêm hàng vào kho")
    print("2. Bán hàng (Tính toán hóa đơn)")
    print("3. Xem báo cáo tổng quan")
    print("4. Thoát chương trình")
    print("=================================================")
    
def add_stock(amount):
    global inventory_stock
    print(f"Đã nhập thành công {amount} sản phẩm.")
    inventory_stock += amount
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    global inventory_stock
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}")
    else:
        return 0
    
def calculate_final_price(quantity, price):
    global inventory_stock, total_revenue
    discount = 0
    vat = 0
    total_temp = quantity * price
    if total_temp >= 1000:
        discount = total_temp * 0.1
        vat = (total_temp - discount) * 0.08
    final_total = total_temp - discount + vat
    inventory_stock -= quantity
    total_revenue += final_total
    bill = f"""
-> Hóa đơn chi tiết:
Số lượng: {quantity} | Đơn giá: ${price}
Tạm tính: ${total_temp}
Giảm giá (10%): ${discount}
Thuế VAT (8%): ${vat}
Tổng thanh toán: ${final_total}
Đã bán thành công!
"""
    print(bill)

def print_report():
    global inventory_stock, total_revenue
    report = f"""
--- BÁO CÁO KINH DOANH ---
Tồn kho hiện tại: {inventory_stock} sản phẩm
Tổng doanh thu: ${total_revenue}
"""
    print(report)

while True:
    menu()
    choice = input("Chọn chức năng (1-4): ")
    match choice:
        case "1":
            print("--- NHẬP HÀNG ---")
            add_quantity = input("Nhập số lượng sản phẩm muốn thêm: ")
            if add_quantity.isdigit():
                add_quantity = int(add_quantity)
                add_stock(add_quantity)
            else:
                print("Dữ liệu nhập vào phải lớn hơn 0 và phải là số")
        case "2":
            print("--- BÁN HÀNG ---")    
            quantity = input("Nhập số lượng mua: ")
            price = input("Nhập đơn giá ($): ")
            if quantity.isdigit() and price.isdigit():
                quantity = int(quantity)
                price = float(price)
                if process_sale(quantity) == 0:
                    calculate_final_price(quantity,price)
            else:
                print("Dữ liệu nhập vào phải lớn hơn 0 và phải là số")
        case "3":
            print_report()
        case "4":
            print("Thoát chương trình thành công!")
            break
        case _:
            print("Lựa chọn không hợp lệ nhập lại")