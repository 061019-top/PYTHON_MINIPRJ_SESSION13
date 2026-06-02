id = 0
list_car = []
type_of_car = (1, 2)
while True:
    choice = input("""
=========================================
    QUẢN LÝ BÃI XE - SMART PARKING
=========================================
1. Check-in (Đăng ký xe vào)
2. Báo cáo tồn kho (Hiển thị danh sách)
3. Tìm kiếm xe (Theo biển sô)
4. Check-out (Xử lý xe ra & Tính phí)
5. Thoát chương trình
=========================================

Nhập lựa chọn của bạn (1-5): """)
    if choice.isdigit():
        choice = int(choice)
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    
    match choice:
        case 1:
            id += 1
            plate = input("Biển số xe: ")
            is_found = False
            for car in list_car:
                if plate == car["plate"]:
                    print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                    is_found = True
                    break
            if not is_found:                
                
                type = input("Loại xe (1: Xe máy, 2: Ô tô): ")
                if type.isdigit():
                    type = int(type)
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                    continue
                if type not in type_of_car:
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                    continue
                
                entry_time = input("Giờ vào (0-24): ")
                if entry_time.isdigit():
                    entry_time = int(entry_time)
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                    continue
                if entry_time < 0 or entry_time > 24:
                    print("Giờ vào không hợp lệ!!!")
                    continue
                new_car = {"ID": id, "plate": plate, "type": type, "entry_time": entry_time}
                list_car.append(new_car)
                print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi")
                
        case 2:
            if not list_car:
                print("[Thông báo: Bãi xe hiện đang trống!]")
                continue
            print(f"{"ID":<4}| {"Biển số xe":<20}| {"Loại xe":<15}| {"Giờ vào":<10}")
            print("-" * 59)
            for car in list_car:
                print(f"{car.get('ID'):<4}| {car.get('plate'):<20}| {car.get('type'):<15}| {car.get('entry_time'):<10} ")
                print("-" * 59)
                
        case 3:
            if not list_car:
                print("[Thông báo: Bãi xe hiện đang trống!]")
                continue
            plate_input = input("Nhập biển số xe càn tìm: ")
            is_found = False
            for car in list_car:
                if car["plate"] == plate_input:
                    print(f"Thông tin chi tiết: {car}")
                    is_found = True
                    continue
            if not is_found:
                print(f"[Lỗi]: Không tìm thấy biển số {plate_input} trong hệ thống!")
             
        case 4:
            if not list_car:
                print("[Thông báo: Bãi xe hiện đang trống!]")
                continue
            price = 5000
            plate_input = input("Nhập biển số xe càn tìm: ")
            is_found = False
            for index, car in enumerate(list_car):
                if car["plate"] == plate_input:
                    is_found = True
                    
                out_time = input("Giờ ra (0-24): ")
                if out_time.isdigit():
                    out_time = int(out_time)
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                    break
                if out_time <= car["entry_time"]:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    break
                
                delete_car = list_car.pop(index)
                print(f"Tổng chi phí phải trả: {(out_time - car["entry_time"]) * price}")
                print(f"[Thành công]: Đã xóa xe ID {delete_car["ID"]} thành công!")
                break
            
            if not is_found:
                print(f"[Lỗi]: Không tìm thấy biển số {plate_input} trong hệ thống!")
                
        case 5:
            print("Thoát chương trình")
            break
        
        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")