import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

devices_list = [
    {'id': 'M01', 'location': 'Mechanical Shop A',
        'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
    {'id': 'M02', 'location': 'Assembly Line B',
        'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
]


def show_devices(devices):
    if not devices:
        print("\nHệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print("\n" + "="*75)
    print("                      --- DANH SÁCH THIẾT BỊ GIÁM SÁT ---")
    print("="*75)
    print(f"{'MÃ TB':<7} | {'VỊ TRÍ PHÂN XƯỞNG':<25} | {'CHỈ SỐ CŨ':<12} | {'CHỈ SỐ MỚI':<12} | {'TRẠNG THÁI'}")
    print("-"*75)
    for device in devices:
        print(f"{device['id']:<7} | {device['location']:<25} | {device['old_index']:<12} | {device['new_index']:<12} | {device['status']}")
    print("="*75)
    logger.info("Đã hiển thị danh sách thiết bị thành công.")


def update_indices(devices):
    device_id = input("Nhập mã thiết bị cần cập nhật: ").strip().upper()
    if not device_id:
        print("[Lỗi]: Mã thiết bị không được để trống!")
        return

    target_device = None
    for device in devices:
        if device['id'] == device_id:
            target_device = device
            break

    if not target_device:
        print(
            f"[Lỗi] (ERR-E01): Mã thiết bị '{device_id}' không tồn tại trong hệ thống!")
        return

    while True:
        try:
            old_index = int(input("Nhập vào chỉ số cũ: "))
            if old_index < 0:
                print("[Lỗi]: Chỉ số cũ phải lớn hơn hoặc bằng 0! Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("[Lỗi]: Chỉ số cũ phải là số nguyên!")
            logger.error(
                "Kỹ thuật viên nhập sai định dạng số tại ô chỉ số cũ.")

    while True:
        try:
            new_index = int(input("Nhập vào chỉ số mới: "))
            if new_index < 0:
                print(
                    "[Lỗi]: Chỉ số mới phải lớn hơn hoặc bằng 0! Vui lòng nhập lại.")
                continue
            if new_index < old_index:
                print(
                    "[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ! Vui lòng nhập lại.")
                logger.error("Số điện mới nhỏ hơn số điện cũ.")
                continue
            break
        except ValueError:
            print("[Lỗi]: Chỉ số mới phải là số nguyên!")
            logger.error(
                "Kỹ thuật viên nhập sai định dạng số tại ô chỉ số mới.")

    target_device['old_index'] = old_index
    target_device['new_index'] = new_index
    print(f"[Thành công]: Thiết bị {device_id} đã được cập nhật số liệu mới.")
    logger.info(f"Cập nhật chỉ số thành công cho thiết bị {device_id}.")


def trigger_overload_alert(devices):
    device_id = input("Nhập mã thiết bị cần duyệt cảnh báo: ").strip().upper()
    if not device_id:
        print("[Lỗi]: Mã thiết bị không được để trống!")
        return

    target_device = None
    for device in devices:
        if device['id'] == device_id:
            target_device = device
            break

    if not target_device:
        print(f"[Lỗi] (ERR-E01): Mã thiết bị '{device_id}' không tồn tại!")
        return

    if target_device['status'] == 'Overload':
        print(
            f"[Lỗi] (ERR-E04): Thiết bị {device_id} đã ở trạng thái Overload từ trước!")
        return

    consumption = target_device['new_index'] - target_device['old_index']
    if consumption > 5000:
        target_device['status'] = 'Overload'
        print(
            f"[Kích hoạt]: Tìm thấy thiết bị {target_device['location']} có lượng tiêu thụ: {consumption:,} kWh -> Chuyển sang Overload!")
        logger.warning(
            f"Thiết bị {device_id} vượt ngưỡng tiêu thụ an toàn ({consumption} kWh)! Đã chuyển sang OVERLOAD.")
    else:
        print(
            f"[Thông báo]: Thiết bị {device_id} hoạt động bình thường (Tiêu thụ: {consumption:,} kWh <= 5,000 kWh).")


def calculate_energy_financials(devices):
    base_price = 3000
    total_consumption = 0

    for device in devices:
        total_consumption += (device['new_index'] - device['old_index'])

    discount_percent = 3 if total_consumption >= 50000 else 0
    total_cost_before_discount = total_consumption * base_price
    total_cost_after_discount = total_cost_before_discount * \
        (1 - discount_percent / 100)

    return (total_consumption, discount_percent, total_cost_after_discount)


def main():
    while True:
        print("\n" + "="*50)
        print("        SMART ENERGY MONITOR - Phòng Cơ Điện")
        print("="*50)
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        print("="*50)

        choice = input("Mới chọn chức năng (1-5): ").strip()

        match choice:
            case '1':
                show_devices(devices_list)
            case '2':
                update_indices(devices_list)
            case '3':
                trigger_overload_alert(devices_list)
            case '4':
                total_dien, chietkhau, tien_phai_tra = calculate_energy_financials(
                    devices_list)
                print("\n-- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG --")
                print(
                    f"Tổng lượng điện tiêu thụ thực tế : {total_dien:,.0f} kWh")
                print(f"Chiết khấu áp dụng              : {chietkhau}%")
                print(
                    f"Tổng chi phí sau chiết khấu     : {tien_phai_tra:,.0f} VND")
            case '5':
                print("\nCảm ơn bạn đã sử dụng hệ thống! Chào tạm biệt.")
                break
            case _:
                print("[Lỗi]: Vui lòng chỉ chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
