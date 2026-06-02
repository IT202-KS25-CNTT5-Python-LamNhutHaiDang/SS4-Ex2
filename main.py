total_revenue = 0
avg_revenue = 0
count = 0

for i in range(1, 8):
    revenue_of_day = float(input(f"Nhập doanh thu ngày thứ {i}: ")) 
    total_revenue += revenue_of_day
    if total_revenue >= 5000000:
        count += 1

avg_revenue = total_revenue / 7

print("Tổng doanh thu cả tuần: ", total_revenue)
print("Doanh thu trung bình mỗi ngày: ", avg_revenue)
print("Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND):  ", count)