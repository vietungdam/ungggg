def show_inventory(list):

    if not list:
        print("Kho hàng hiện đang trống.")
    else:
        print(f"{'Mã (ID)':<10} | {'Tên hàng hóa':<20} | {'Số lượng':<10}")
        print("-" * 46)
        for item in list:
            print(f"{item['id']:<10} | {item['name']:<20} | {item['quantity']:<10}")

def add_item(list):
    while True:
        item_id = input("Nhập mã hàng hóa  ")
        if item_id == "":
            print("Nhập lại.")
        else:
            is_duplicate = False
            for item in list:
                if item.get('id') == item_id:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print("Vui lòng nhập mã khác.")
            else:
                break

    while True:
        item_name = input("Nhập tên hàng hóa: ")
        if item_name == "":
            print("Tên hàng hóa không được để trống! Nhập lại.")
        else:
            break

    while True:
        try:
            quantity = int(input("Nhập số lượng tồn kho: "))
            if quantity <= 0:
                print("Số lượng phải lớn hơn 0! Nhập lại.")
            else:
                break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

    list.append({
        'id': item_id,
        'name': item_name,
        'quantity': quantity
    })
    print("Thêm hàng hóa vào kho thành công!")

def update_quantity(list):
    item_id = input(" (ID) cần cập nhật: ")
    
    for item in list:
        if item['id'] == item_id:
            while True:
                input_str = input(f"Nhập số lượng mới cho '{item['name']}': ")
                
                if not input_str.isdigit():
                    print("Vui lòng nhập một số nguyên hợp lệ!")
                else:
                    new_quantity = int(input_str)
                    item.get('quantity') = new_quantity
                    print("Cập nhật số lượng thành công!")
                    return
    
    print("Không tìm thấy mã hàng hóa này trong kho!")

def main():
    list = []
    
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO HÀNG TẠP HÓA ===")
        print("1. Xem danh sách hàng tồn kho")
        print("2. Nhập thêm hàng hóa mới")
        print("3. Cập nhật số lượng tồn kho")
        print("4. Thoát chương trình")
        
        choice = input("Mời bạn chọn chức năng : ")
        
        if choice == '1':
            show_inventory(list)
        elif choice == '2':
            add_item(list)
        elif choice == '3':
            update_quantity(list)
        elif choice == '4':
            print("thoats r nhes")
            break
        else:
            print("Lựa chọn không hợp lệ")

main()