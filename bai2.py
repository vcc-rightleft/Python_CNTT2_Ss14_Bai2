# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng (Cách 2: Pure function nhận tham số và trả về giá trị)
def add_reward_points(current_total, points_earned):
    # Tính toán dựa trên tham số truyền vào, không động chạm trực tiếp vào biến toàn cục
    new_total = current_total + points_earned
    print("Đã cộng thêm", points_earned, "điểm.", end=" ")
    return new_total

# Khách mua hàng được thưởng 50 điểm
# Gọi hàm, truyền điểm cũ vào và hứng giá trị trả về để cập nhật điểm mới
total_points = add_reward_points(total_points, 50)

# In ra kết quả phần còn lại trên cùng một dòng
print("Tổng điểm hiện tại của khách hàng:", total_points)