print("Hệ thống xếp hàng")
name = str(input("Nhập họ và tên bệnh nhân"))
age = int(input("Nhập tuổi bệnh nhân"))
if(age > 0 and age < 130):
    if(age < 80):
        print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
    elif(age > 80):
        print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
    else:
        print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
else:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
