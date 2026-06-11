def menu():
    print("====== QUẢN LÝ DANH SÁCH KHÁCH HÀNG VÀ PHÂN HẠNG THÀNH VIÊN =======")
    print("1. Hiển thị danh sách khách hàng")
    print("2. Đăng ký khách hàng mới")
    print("3. Cập nhật thông tin giao dịch")
    print("4. Xóa dữ liệu khách hàng")
    print("5. Tìm kiếm khách hàng")
    print("6. Thống kê phân hạng thành viên")
    print("7. Phân hạng khách hàng tự động")
    print("8. Thoát chương trình")

def input_data(prompt, dtype="str"):
    while True:
        val = input(prompt)
        if val.strip() == "":
            print("Không được bỏ trống!")
            continue
        if dtype == "int":
            try:
                num = int(val)
                if num < 0:
                    print("Phải >= 0")
                    continue
                return num
            except:
                print("Sai định dạng, nhập lại!")
                continue
        if dtype == "phone":
            if val.isdigit():
                return val
            else:
                print("Số điện thoại chỉ gồm số!")
                continue
        return val

def classify_customer(spend):
    if spend < 5000000: return ("Đồng", "0%")
    elif spend < 15000000: return ("Bạc", "2%")
    elif spend < 30000000: return ("Vàng", "5%")
    else: return ("Kim Cương", "10%")

def show_customers(ds):
    if not ds:
        print("Danh sách trống.")
        return
    print("Mã | Tên | SĐT | Chi tiêu | Số lần | CK | Hạng")
    for kh in ds:
        print(kh["id"], kh["name"], kh["phone"], kh["spend"], kh["buy"], kh["discount"], kh["rank"])

def add_customer(ds):
    ma = input_data("Nhập mã KH: ")
    for kh in ds:
        if kh["id"].lower() == ma.lower():
            print("Mã khách hàng đã tồn tại!")
            return
    ten = input_data("Nhập tên KH: ")
    sdt = input_data("Nhập số điện thoại: ", "phone")
    chi = input_data("Nhập tổng chi tiêu: ", "int")
    lan = input_data("Nhập số lần mua: ", "int")
    hang, ck = classify_customer(chi)
    ds.append({"id":ma,"name":ten,"phone":sdt,"spend":chi,"buy":lan,"discount":ck,"rank":hang})
    print("Đã thêm khách hàng thành công!")

def update_customer(ds):
    ma = input_data("Nhập mã KH cần cập nhật: ")
    for kh in ds:
        if kh["id"].lower() == ma.lower():
            print("Đã tìm thấy, nhập thông tin mới:")
            kh["phone"] = input_data("SĐT mới: ", "phone")
            kh["spend"] = input_data("Tổng chi tiêu mới: ", "int")
            kh["buy"] = input_data("Số lần mua mới: ", "int")
            hang, ck = classify_customer(kh["spend"])
            kh["rank"], kh["discount"] = hang, ck
            print("Cập nhật thành công!")
            return
    print("Không tìm thấy khách hàng!")

def delete_customer(ds):
    ma = input_data("Nhập mã KH cần xóa: ")
    for kh in ds:
        if kh["id"].lower() == ma.lower():
            confirm = input("Bạn có chắc muốn xóa? (Y/N): ")
            if confirm.lower() == "y":
                ds.remove(kh)
                print("Khách hàng đã được xóa!")
            else:
                print("Hủy thao tác.")
            return
    print("Không tìm thấy khách hàng!")

def search_customer(ds):
    key = input_data("Nhập mã hoặc tên KH: ")
    found = []
    for kh in ds:
        if key.lower() == kh["id"].lower() or key.lower() in kh["name"].lower():
            found.append(kh)
    if not found:
        print("Không tìm thấy khách hàng!")
    else:
        show_customers(found)

def main():
    customers = []  
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                 show_customers(customers)
            case "2": 
                add_customer(customers)
            case "3": 
                update_customer(customers)
            case "4": 
                delete_customer(customers)
            case "5": 
                search_customer(customers)
            case "6": 
                print()
            case "7":
                print()
            case "8":
                print("Thoát chương trình! Cảm ơn bạn đã sử dụng dịch vụ")
                break
            case _: 
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại")
main()
