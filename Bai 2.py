sum = 0
count = 0
for salary in range (1,8):
    salary_input = int(input(f"Nhập doanh thu ngày {salary}: "))
    sum += salary_input
    if salary_input >= 5000000:
        count += 1

avg = sum // 7
print("--- Báo cáo doanh thu ---")
print(f"Doanh thu cả tuần là: {sum}")
print(f"Doanh thu trung bình mỗi ngày: {avg}")
print(f"Số ngày đạt doanh thu muc tiêu (>= 5000000 VND): {count}")
