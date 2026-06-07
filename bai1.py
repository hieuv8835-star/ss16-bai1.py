# Danh sách chẩn đoán hiện tại
patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa và thêm bệnh án
def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa chuỗi
    raw_diagnosis = raw_diagnosis.strip().title()
    
    # Thêm nguyên cụm vào list
    current_list.append(raw_diagnosis)
    
    return current_list


# Dữ liệu nhập sai định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm xử lý
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

# In kết quả
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)