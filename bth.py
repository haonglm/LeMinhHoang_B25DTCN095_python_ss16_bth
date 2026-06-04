blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

# Chức năng 1: Xem danh sách túi máu trong kho
def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("\n--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<8} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | {'Ngày Hết Hạn'}")
    print("-" * 65)
    
    total_volume = 0
    for bag in inventory:
        list_split = bag.split('-')
        
        if "" in list_split:
            find_index_empty = list_split.index("")
            list_split[find_index_empty - 1] = list_split[find_index_empty - 1] + "-"
            list_split.pop(find_index_empty)
            
        # Trích xuất dữ liệu sau khi split
        bag_id = list_split[0]
        donor_name = list_split[1]
        blood_type = list_split[2]
        volume = int(list_split[3])
        expiry_date = list_split[4]
        
        # Cộng dồn tổng thể tích
        total_volume += volume
        
        print(f"{bag_id:<8} | {donor_name:<16} | {blood_type:<8} | {volume:<3} ml   | {expiry_date}")
        
    print("-" * 65)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


# Chức năng 2: Nhập túi máu mới
def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    while True:
        new_id = input("Nhập mã túi máu mới: ").strip().upper()
        if new_id == "":
            print("Lỗi: Mã túi máu không được để trống!")
            continue
            
        # Kiểm tra trùng mã túi máu trong chuỗi
        is_duplicate = False
        for bag in inventory:
            list_split = bag.split('-')
            if new_id == list_split[0]:
                is_duplicate = True
                break
                
        if is_duplicate:
            print(f"Lỗi: Mã túi máu {new_id} đã tồn tại! Vui lòng nhập mã khác.")
            continue
        else:
            break

    while True:
        new_name = input("Nhập tên người hiến: ").strip().title()
        if new_name == "":
            print("Lỗi: Tên người hiến không được để trống!")
            continue
        else:
            break

    new_type = input("Nhập nhóm máu: ").strip().upper()

    while True:
        volume_input = input("Nhập thể tích (ml): ").strip()
        # kiểm tra không phải số
        if not volume_input.isdigit():
            print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
            continue
            
        volume_int = int(volume_input)
        if volume_int <= 0:
            print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
            continue
        else:
            break

    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    # mảng lưu thông tin đã tách
    new_bag_data = [new_id, new_name, new_type, str(volume_int), expiry_date]
    
    # join để gộp mảng thành chuỗi
    new_bag_string = "-".join(new_bag_data)
    
    inventory.append(new_bag_string)
    print(f"Thành công: Đã nhập túi máu {new_id} vào kho!")


# Chức năng 3: Gia hạn ngày hết hạn
def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    search_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    
    if search_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    flag_index = -1
    target_bag = None

    # Duyệt tìm vị trí index của chuỗi chứa mã cần sửa trong danh sách
    for index, bag in enumerate(inventory):
        list_split = bag.split('-')
        if search_id == list_split[0]:
            flag_index = index
            target_bag = bag
            break

    if flag_index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {search_id} trong kho!")
    else:
        new_expiry = input("Nhập ngày hết hạn mới: ").strip()
        
        # Thực hiện Cắt chuỗi rồi Sửa phần tử cuối sau đó ghép lại chuỗi mới
        bag_elements = target_bag.split('-')
        bag_elements[4] = new_expiry  # Sửa ngày hết hạn ở vị trí cuối cùng
        
        new_bag_string = "-".join(bag_elements)
        
        # Ghi đè chuỗi mới vào đúng vị trí index cũ
        inventory[flag_index] = new_bag_string
        print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {search_id}!")


# Chức năng 4: Xuất / Hủy túi máu
def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    delete_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    
    if delete_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    target_bag_str = None
    for bag in inventory:
        list_split = bag.split('-')
        if delete_id == list_split[0]:
            target_bag_str = bag
            break

    if target_bag_str is None:
        print(f"Lỗi: Không tìm thấy túi máu {delete_id} trong kho!")
    else:
        # Xóa chuỗi tìm được ra khỏi List của kho máu
        inventory.remove(target_bag_str)
        print(f"Thành công: Đã xuất túi máu {delete_id} khỏi kho!")

if __name__ == '__main__':
    while True:
        print("""
        === HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
        1. Xem danh sách túi máu trong kho
        2. Nhập túi máu mới
        3. Gia hạn / Sửa ngày hết hạn
        4. Xuất / Hủy túi máu
        5. Thoát chương trình 
        ======================================== 
        """)

        choice = int(input("Chọn chức năng (1-5): "))

        match choice:
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case 1:
                display_inventory(blood_inventory)
            case 2:
                add_blood_bag(blood_inventory)
            case 3:
                update_expiry(blood_inventory)
            case 4:
                remove_blood_bag(blood_inventory)
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")