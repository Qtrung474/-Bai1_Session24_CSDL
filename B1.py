"""
--- PHẦN PHÂN TÍCH LỖI (CODE REVIEW) ---

1. Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài đang vi phạm: 
   Tính Đóng gói (Encapsulation). Việc để lộ dữ liệu nội bộ ra ngoài khiến trạng thái của đối tượng bị thay đổi mất kiểm soát.

2. Để ngăn chặn truy cập và gán giá trị tự do, cần đổi tên thuộc tính total_amount thành: 
   __total_amount (nhằm kích hoạt cơ chế Name Mangling che giấu thuộc tính trong Python).

3. Để các phần khác vẫn xem được tổng tiền (chỉ đọc, không sửa) sau khi đã che giấu, ta dùng Decorator: 
   @property (biến phương thức thành một thuộc tính chỉ đọc - read-only property).

4. Tại dòng lệnh self.vat_rate = new_rate, thực chất Python đang: 
   Tạo ra một biến đối tượng (Instance Attribute) mới tên là vat_rate nằm riêng bên trong order_table1. Biến này che khuất (shadow) biến của lớp, khiến Bàn 1 dùng mức thuế riêng, các bàn khác vẫn dùng thuế cũ. Python không hề cập nhật biến của lớp (Class Attribute).

5. Để cập nhật thuế cho toàn bộ hóa đơn, cấu trúc lại hàm update_vat_rate bằng: 
   Decorator @classmethod và thay tham số self bằng tham số cls (đại diện cho chính Class đó).
"""

class CoffeeOrder:
    vat_rate = 0.10
    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0
    @property
    def total_amount(self):
        return self.__total_amount
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price
    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * self.vat_rate)
    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")
order_table1.add_item(50000)
order_table2.add_item(30000)
try:
    order_table1.total_amount = 0
except AttributeError:
    print("Lỗi bảo mật đã được chặn: Không thể ghi đè tổng tiền từ bên ngoài!")
CoffeeOrder.update_vat_rate(0.08)
print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")