# phân tích lỗi: biến tích lũy total_students có phạm vi quá rộng. vì nằm ngoài vòng lặp quản lý chi nhánh nó biến thành một bộ đếm dồn tổng toàn bộ công ty từ đầu đến cuối thay vì thực hiện nhiệm vụ gom nhóm độc lập cho từng địa điểm

students = [
    [30,25,28], 
    [20,22, 18],
    [35,32,30]
]

for branch in range(len(students)):

    # trả về 0 khi bắt đầu mỗi chi nhánh mới
    total_students = 0
    
    for classroom in range(len(students[branch] ) ) :
        otal_students += students[branch] [classroom]

    print(f"Chi nhánh {branch + 1}: {total_students} học viên")