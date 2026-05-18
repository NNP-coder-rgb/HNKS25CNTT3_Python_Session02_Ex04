# Phân tích và đề xuất giải pháp:
# input: các biến đầu vào:
    # + age: tuổi int
    # + systolic : huyết áp int
    # + sugar: lượng đường int
# output là các giá trị đã khai báo và có đủ điều kiện

# Đề xuất giải pháp:
    # + Giải pháp 1(plat logic): Gộp điều kiện
    #     Chúng ta sẽ dùng các toán tử logic như and or not để gộp điều kiện
    # + Giải pháp 2(Nested If): Điều kiện lông nhau
    #   Thay vì chúng ta gộp tất cả trong một lệnh if thì chúng ta có thể phân luồng chia 
    #   thành các khối lệnh if else lồng nhau

# So sánh:
# Độ ngắn gọn của code
    # GP1: Ngắn gọn hơn tốn ít dòng hơn
    # GP2: Dài hơn, tốn nhiều dòng code hơn
# Độ phức tạp khi đọc code
    # GP1: độ phức tạp thấp hơn
    # GP2: Độ phức tạp cao hơn nhưng dễ đọc vì được thụt dòng chuẩn
# Trải nghiệm người dùng & giá trị y khoa
    # GP1: Thấp, thông báo lỗi chung chung không rõ ràng
    # GP2: Cao, thông báo lỗi rõ ràng, từng lỗi, vì lý do gì

# Chốt lựa chọn: Lựa chọn Giải pháp 2(Nested If) vì Nó đảm bảo được tiêu chí rõ ràng 
# mạch lạc dễ debug nếu gặp bug
age = int(input('Nhập vào tuổi của BN: '))
systolic = int(input('Nhập vào huyết áp của BN: '))
sugar = int(input('Nhập vào lượng đường của BN: '))

if systolic < 0 or sugar < 0 or age > 75:
    print('Lỗi: huyết áp và lượng đường phải lớn hơn 0 và tuổi phải nỏ hơn 75 tuổi')
else:
    if age >= 75:
        print('TỪ CHỐI PHẪU THUẬT: Bệnh nhân này đã vượt quá số tuổi có thể phẫu thuật')
    elif systolic < 90 or systolic > 140:
        print('TỪ CHỐI PHẪU THUẬT: Huyết áp bệnh nhân phải nằng trong khoảng 90 - 140')
    elif sugar >= 150:
        print('TỪ CHỐI PHẪU THUẬT: lượng đường trong máu phải nhỏ hơn 150mg/dl')
    else:
        print('ĐỦ ĐIỀU KIÊN PHẪU THUẬT')