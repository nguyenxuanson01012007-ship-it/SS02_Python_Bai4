
print("HỆ THỐNG SÀNG LỌC ĐIỀU KIỆN PHẪU THUẬT")
age = int(input("Nhập Tuổi bệnh nhân: "))
systolic_bp = int(input("Nhập Huyết áp tâm thu (mmHg): "))
blood_sugar = int(input("Nhập Đường huyết (mg/dL): "))

if age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("[LỖI]: Dữ liệu nhập vào không hợp lệ!")

else:
    print(" KẾT QUẢ SÀNG LỌC Y KHOA ")
    if age < 75 and (90 <= systolic_bp <= 140) and blood_sugar < 150:
        print("Trạng thái: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        print("Chỉ dẫn: Tiến hành lập hồ sơ chuyển vào phòng mổ.")
        
    else:
        print("Trạng thái: TỪ CHỐI PHẪU THUẬT")
        print("Lý do chi tiết lâm sàng:")
        
        if age >= 75:
            print(f"Tuổi quá cao ({age} >= 75 tuổi)")
            
        if systolic_bp < 90 or systolic_bp > 140:
            print(f"Huyết áp không ổn định ({systolic_bp} mmHg, an toàn: 90-140 mmHg)")
            
        if blood_sugar >= 150:
            print(f"Đường huyết quá cao ({blood_sugar} mg/dL, an toàn: < 150 mg/dL)")