import sys

class RestaurantBill:
    def __init__(self, id, customer_name, table_number, food_amount, vat_rate, service_fee, discount):
        self.id = id
        self.customer_name = customer_name
        self.table_number = table_number
        self.food_amount = food_amount
        self.vat_rate = vat_rate
        self.service_fee = service_fee
        self.discount = discount
        self.total_bill = 0
        self.bill_type = "Chưa phân loại"

    def calculate_total_bill(self):
        self.total_bill = self.food_amount + (self.food_amount * self.vat_rate/100)  + self.service_fee - self.discount

    def classify_bill(self):
        if self.total_bill >= 5000000:
            self.bill_type = "VIP"
        elif self.total_bill >= 2000000:
            self.bill_type = "Lớn"
        elif self.total_bill >= 500000:
            self.bill_type = "Trung bình"
        else:
            self.bill_type = "Nhỏ"

class RestaurantBillManager:
    def __init__(self):
        self.bills = []

    def add_bill(self):
        input_id = input("Nhập mã hóa đơn: ").strip()
        if not input_id:
            print("Mã hóa đơn không được để trống!")
            return
        for bil in self.bills:
            if input_id.lower() == bil.id.lower():
                print("Mã hóa đơn đã tồn tại!")
                return
            
        input_customer_name = input("Nhập tên khách hàng: ").strip()
        if not input_customer_name:
            print("Tên khách hàng không được để trống!")
            return

        try:
            input_table_number = int(input("Nhập số bàn: "))
        except ValueError:
            print("Tiền món ăn phải là số nguyên!")
            return
        if not input_table_number:
            print("Số bàn không được để trống!")
            return

        try:
            input_food_amount = int(input("Nhập tiền món ăn: "))
        except ValueError:
            print("Tiền món ăn phải là số nguyên!")
            return
        if input_food_amount < 0:
            print("Tiền món ăn không được âm!")
            return

        try:
            input_vat_rate = int(input("Nhập tỷ lệ VAT: "))
        except ValueError:
            print("Tỷ lệ VAT phải là số nguyên!")
            return
        if input_vat_rate <= 0 or input_vat_rate >= 100:
            print("Tỷ lệ VAT phải là số từ 0 đến 100!")
            return
        
        try:
            input_service_fee = int(input("Nhập phí dịch vụ: "))
        except ValueError:
            print("Phí dịch vụ phải là số nguyên!")
            return
        if input_service_fee < 0:
            print("Phí dịch vụ không được âm!")
            return
        
        try:
            input_discount = int(input("Nhập giảm giá: "))
        except ValueError:
            print("Giảm giá phải là số nguyên!")
            return
        if input_discount < 0:
            print("Giảm giá không được âm!")
            return
        
        new_bill = RestaurantBill(input_id, input_customer_name, input_table_number, input_food_amount, input_vat_rate, input_service_fee, input_discount)
        new_bill.calculate_total_bill()
        new_bill.classify_bill()

        self.bills.append(new_bill)
        print("Đã thêm hóa đơn bàn ăn mới thành công!")

    def show_all(self):
        if not self.bills:
            print("Danh sách hóa đơn bàn ăn đang rỗng!")
        else:
            print(f"{'Mã hóa đơn':<10} | {'Tên khách hàng':<20} | {'Số bàn':<10} | {'Tiền món ăn':<20} | {'Tỷ lệ VAT':<10} | {'Phí dịch vụ':<20} | {'Giảm giá':<20} | {'Tổng tiền hóa đơn':<20} | {'Phân loại hóa đơn':<20}")
            for bill in self.bills:
                print(f"{bill.id:<10} | {bill.customer_name:<20} | {bill.table_number:<10} | {bill.food_amount:<20} | {bill.vat_rate:<10} | {bill.service_fee:<20} | {bill.discount:<20} | {bill.total_bill:<20} | {bill.bill_type:<20}")

    def update_bill(self):
        update_id = input("Nhập mã hóa đơn cần cập nhật: ").strip()
        found = False
        for bill in self.bills:
            if (update_id.lower() == bill.id.lower()):
                found = True
                try:
                    update_food_amount = int(input("Nhập tiền món ăn: "))
                except ValueError:
                    print("Tiền món ăn phải là số nguyên!")
                    return
                if update_food_amount < 0:
                    print("Tiền món ăn không được âm!")
                    return

                try:
                    update_vat_rate = int(input("Nhập tỷ lệ VAT: "))
                except ValueError:
                    print("Tỷ lệ VAT phải là số nguyên!")
                    return
                if update_vat_rate <= 0 or update_vat_rate >= 100:
                    print("Tỷ lệ VAT phải là số từ 0 đến 100!")
                    return
                
                try:
                    update_service_fee = int(input("Nhập phí dịch vụ: "))
                except ValueError:
                    print("Phí dịch vụ phải là số nguyên!")
                    return
                if update_service_fee < 0:
                    print("Phí dịch vụ không được âm!")
                    return
                
                try:
                    update_discount = int(input("Nhập giảm giá: "))
                except ValueError:
                    print("Giảm giá phải là số nguyên!")
                    return
                if update_discount < 0:
                    print("Giảm giá không được âm!")
                    return
                
                bill.food_amount = update_food_amount
                bill.vat_rate = update_vat_rate
                bill.service_fee = update_service_fee
                bill.discount = update_discount
                bill.calculate_total_bill()
                bill.classify_bill()
                
                print("Cập nhật hóa đơn thành công!")
                break

        if not found:
            print("Không tìm thấy hóa đơn cần cập nhật!")
            
    def delete_bill(self):
        delete_id = input("Nhập mã hóa đơn cần Xóa: ").strip()
        found = False
        for bill in self.bills:
            if (delete_id.lower() == bill.id.lower()):
                found = True
                confirm = input("Bạn có chắc muốn xóa hóa đơn này không (Y/N): ")
                if confirm.lower() == "y":
                    self.bills.remove(bill)
                    print("Đã xóa hóa đơn!")
                    break
                elif confirm.lower() == "n":
                    print("Đã hủy thao tác xóa!")
                    break
                else:
                    print("Lựa chọn không hợp lệ!")
                    break
        if not found:
            print("Không tìm thấy hóa đơn cần xóa!")

    def search_product(self):
        if not self.bills:
            print("Danh sách hóa đơn bàn ăn đang rỗng")
            return
        search = input("Nhập tên hoặc số bàn cần tìm: ").strip()
        if not search:
            print("Tên hoặc số bàn không được để trống!")
            return
        found = False
        print(f"{'Mã hóa đơn':<10} | {'Tên khách hàng':<20} | {'Số bàn':<10} | {'Tiền món ăn':<20} | {'Tỷ lệ VAT':<10} | {'Phí dịch vụ':<20} | {'Giảm giá':<20} | {'Tổng tiền hóa đơn':<20} | {'Phân loại hóa đơn':<20}")
        for bill in self.bills:
            if (search.lower() in bill.customer_name.lower()) or (search == str(bill.table_number)):
                found = True
                print(f"{bill.id:<10} | {bill.customer_name:<20} | {bill.table_number:<10} | {bill.food_amount:<20} | {bill.vat_rate:<10} | {bill.service_fee:<20} | {bill.discount:<20} | {bill.total_bill:<20} | {bill.bill_type:<20}")
        if not found:
            print("Không tìm thấy hóa đơn phù hợp!")

def menu():
    print("""
================MENU================
1. Hiển thị danh sách hóa đơn bàn ăn
2. Thêm hóa đơn mới
3. Cập nhật hóa đơn
4. Xóa hóa đơn
5. Tìm kiếm hóa đơn
6. Thoát
====================================
""")
    
def main():
    Restaurant_Bill_Manager = RestaurantBillManager()
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                Restaurant_Bill_Manager.show_all()
            case "2":
                Restaurant_Bill_Manager.add_bill()
            case "3":
                Restaurant_Bill_Manager.update_bill()
            case "4":
                Restaurant_Bill_Manager.delete_bill()
            case "5":
                Restaurant_Bill_Manager.search_product()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý nhà hàng!")
                sys.exit(0)
            case _:
                print("Lựa chọn của bạn không hợp lệ!")

if __name__ == "__main__":
    main()