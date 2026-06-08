def find_patient_index(records, patient_id):
    target_id = patient_id.strip().upper()
    for index, record in enumerate(records):
        # Tách chuỗi bằng dấu '-' để lấy Mã BN ở vị trí đầu tiên
        info = record.split("-")
        if info[0].strip().upper() == target_id:
            return index
    return -1

def display_records(records):
    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    for idx, record in enumerate(records, start=1):
        info = record.split("-")
        p_id = info[0].strip()
        p_name = info[1].strip()
        p_yob = info[2].strip()
        p_diag = info[3].strip()
        
        print(f"{idx}. [{p_id}] {p_name:<18} | Năm sinh: {p_yob} | Chẩn đoán: {p_diag}")
    print("--------------------------------------------------------------------------")


def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    p_id = input("Nhập mã bệnh nhân: ").strip()
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return
    p_id_formatted = p_id.upper()
    
    if find_patient_index(records, p_id_formatted) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    p_name = input("Nhập tên bệnh nhân: ").strip()
    if not p_name:
        print("Tên bệnh nhân không được để trống!")
        return
    p_name_cleaned = p_name.replace("-", " ")
    p_name_formatted = " ".join(p_name_cleaned.split()).title()

    current_year = 2026
    while True:
        p_yob = input("Nhập năm sinh: ").strip()
        if p_yob.isdigit():
            year_int = int(p_yob)
            if 1900 <= year_int <= current_year:
                p_yob_formatted = p_yob
                break
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    p_diag = input("Nhập chẩn đoán: ").strip()
    if not p_diag:
        print("Chẩn đoán không được để trống!")
        return
    p_diag_cleaned = p_diag.replace("-", " ")
    p_diag_formatted = " ".join(p_diag_cleaned.split()).capitalize()

    new_record = "-".join([p_id_formatted, p_name_formatted, p_yob_formatted, p_diag_formatted])
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")


def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    p_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    
    index = find_patient_index(records, p_id)
    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {p_id.upper()}!")
        return

    info = records[index].split("-")
    print(f"\nTìm thấy bệnh nhân: {info[1]}")
    print(f"Chẩn đoán hiện tại: {info[3]}")
    
    new_diag = input("Nhập chẩn đoán mới: ").strip()
    if not new_diag:
        print("Chẩn đoán mới không được để trống!")
        return
        
    new_diag_cleaned = new_diag.replace("-", " ")
    info[3] = " ".join(new_diag_cleaned.split()).capitalize()

    records[index] = "-".join(info)
    print("\nCập nhật chẩn đoán thành công!")


def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    
    cnt_child = 0
    cnt_adult = 0
    cnt_elderly = 0
    current_year = 2026

    for record in records:
        info = record.split("-")
        yob = int(info[2])
        age = current_year - yob

        if age < 16:
            cnt_child += 1
        elif age <= 60:
            cnt_adult += 1
        else:
            cnt_elderly += 1

    print(f"Trẻ em: {cnt_child} bệnh nhân")
    print(f"Trưởng thành: {cnt_adult} bệnh nhân")
    print(f"Người cao tuổi: {cnt_elderly} bệnh nhân")
    print("--------------------------------------")

def main():
    patient_records = [
        "BN001-Nguyen Van A-1985-Viem Phoi",
        "BN002-Tran Thi B-1990-Sot Xuat Huyet",
        "BN003-Le Van C-2015-Viem Phe Quan"
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("================================================== ")
        
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                display_records(patient_records)
            case "2":
                add_patient(patient_records)
            case "3":
                update_diagnosis(patient_records)
            case "4":
                generate_age_report(patient_records)
            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại số từ 1-5!")


main()