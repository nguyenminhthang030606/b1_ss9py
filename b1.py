# sau khi chạy delivery_orders.insert(0, "GE000") thì giá trị sẽ được thêm vào đầu mảng và các phần tử sẽ dịch sang phải 1 vị trí , index tăng lên 1
# delivery_orders[1] = "GE002-UPDATED" sửa sai đơn vị vì vị trí đã dịch sang phải nên sẽ sửa GE001 thay vì sửa GE002
# Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở vị trí index 2
# delivery_orders.remove(3) gây lỗi vì remove  tìm và xóa theo gtri value chứ không phải theo index
# Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh delivery_orders.remove("GE003-CANCEL")
# Phương thức pop() có tác dụng xóa 1 phần tử khỏi list nếu không chuyền tham số mặc định xóa phần tử cuối
# chương trình báo lỗi khi in biến transferred_order vì biến chưa được khởi tạo
# Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần tạo biến gán giá trị cho pop sau đó in biến đó ra là lấy được giá trị
# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)

