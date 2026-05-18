 # Input : Họ và tên bệnh nhân
# Mã bệnh án (Định dạng nội bộ, ví dụ: BN1024, BA9901...)
# Khoa/Phòng khám chỉ định (Ví dụ: Khoa Nội, Phòng Khám Mắt, Răng Hàm Mặt...)
 # Output: Phiếu khám bệnh điện tử 
 
 # giả pháp : 
 # nhân viên sẽ nhập vào những mục trên rồi từ những mục đó chương trình sẽ cho ra một phiếu khám bệnh điện tử với đầy đủ những mục đó 
 # các hàm sử dụng : input , str , print 
 
#input 
full_name = input ("vui lòng nhập họ tên : ")
medical_record_code = str (input ("vui lòng nhập mã bệnh án : "))
destination = input("Vui lòng nhập khoa/phòng khám : ") 

#output 

print("--- PHIẾU KHÁM BỆNH ĐIỆN TỬ---")
print("TÊN BỆNH NHÂN ",full_name)
print(" MÃ BA:  ",medical_record_code)
print("CHUYỂN TỚI :",destination) 

