saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == '1':
        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("Danh sách sổ tiết kiệm:")
            # Dùng vòng lặp for cơ bản qua chiều dài của List (Session 09)
            for i in range(len(saving_accounts)):
                acc = saving_accounts[i]
                print(f"{i + 1}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
                
    elif choice == '2':
        # Xử lý chuỗi bằng các hàm String đã học (Session 07, 08)
        account_id = input("Nhập mã sổ tiết kiệm: ")
        account_id = account_id.strip().upper().replace(" ", "")
        
        is_duplicate = False
        for acc in saving_accounts:
            if acc['account_id'] == account_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue
            
        customer_name = input("Nhập tên khách hàng: ")
        customer_name = customer_name.strip()
        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue
            
        balance_input = input("Nhập số tiền gửi: ")
        term_input = input("Nhập kỳ hạn gửi theo tháng: ")
        
        # Dùng hàm .isdigit() của String để kiểm tra dữ liệu nhập vào
        if balance_input.isdigit() == False or term_input.isdigit() == False or int(balance_input) <= 0 or int(term_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
            
        balance = int(balance_input)
        term_months = int(term_input)
        
        rate_input = input("Nhập lãi suất năm: ")
        # Kiểm tra số thực bằng cách xóa 1 dấu chấm đi và kiểm tra các ký tự còn lại có phải là số không
        check_rate = rate_input.replace(".", "", 1)
        if check_rate.isdigit() == False or float(rate_input) <= 0:
            print("Lãi suất không hợp lệ!")
            continue
            
        interest_rate = float(rate_input)
            
        # Sử dụng Dictionary (Session 11)
        new_account = {
            "account_id": account_id,
            "customer_name": customer_name,
            "balance": balance,
            "term_months": term_months,
            "interest_rate": interest_rate,
            "status": "active"
        }
        # Thêm vào List (Session 09)
        saving_accounts.append(new_account)
        print("Mở sổ tiết kiệm mới thành công!")

    elif choice == '3':
        account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ")
        account_id = account_id.strip().upper().replace(" ", "")
        
        target_account = None
        for acc in saving_accounts:
            if acc['account_id'] == account_id:
                target_account = acc
                break
                
        if target_account == None:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue
            
        if target_account['status'] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue
            
        customer_name = input("Nhập tên khách hàng mới: ")
        customer_name = customer_name.strip()
        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue
            
        balance_input = input("Nhập số tiền gửi mới: ")
        term_input = input("Nhập kỳ hạn mới theo tháng: ")
        
        if balance_input.isdigit() == False or term_input.isdigit() == False or int(balance_input) <= 0 or int(term_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
            
        balance = int(balance_input)
        term_months = int(term_input)
        
        rate_input = input("Nhập lãi suất năm mới: ")
        check_rate = rate_input.replace(".", "", 1)
        if check_rate.isdigit() == False or float(rate_input) <= 0:
            print("Lãi suất không hợp lệ!")
            continue
            
        interest_rate = float(rate_input)
            
        # Cập nhật giá trị trong Dictionary (Session 11)
        target_account['customer_name'] = customer_name
        target_account['balance'] = balance
        target_account['term_months'] = term_months
        target_account['interest_rate'] = interest_rate
        print("Cập nhật thông tin thành công!")

    elif choice == '4':
        account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ")
        account_id = account_id.strip().upper().replace(" ", "")
        
        target_account = None
        for acc in saving_accounts:
            if acc['account_id'] == account_id:
                target_account = acc
                break
                
        if target_account == None:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue
            
        if target_account['status'] == "closed":
            print("Không thể thao tác với sổ tiết
