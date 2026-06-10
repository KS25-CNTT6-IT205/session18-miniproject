def show_orders(orders_list):
    print("\n--- DANH SÁCH ĐƠN HÀNG ---")
    if not orders_list:
        print("Hiện tại chưa có đơn hàng nào trong hệ thống.")
        return
    print(f"{'MÃ ĐƠN':<10} | {'TÊN ĐẠI LÝ':<25} | {'GIÁ TRỊ (VND)':<15} | {'TRẠNG THÁI':<15}")
    print("-" * 75)
    for order in orders_list:
        print(f"{order['id']:<10} | {order['name']:<25} | {order['price']:<15,} | {order['status']:<15}")
    print("-" * 75)


def create_order(orders_list):
    print("\n--- TẠO MỚI ĐƠN HÀNG ---")
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()
        if not order_id:
            print("[Lỗi]: Mã đơn hàng không được để trống!")
            continue
            
        is_duplicate = False
        for order in orders_list:
            if order['id'] == order_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print("ERR-01 [Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống!")
            return 
        break

    while True:
        agent_name = input("Nhập tên đại lý: ").strip()
        if not agent_name:
            print("[Lỗi]: Tên đại lý không được để trống!")
            continue
        break

    while True:
        price_str = input("Nhập giá trị đơn hàng (VND): ").strip()
        try:
            price = float(price_str)
            if price <= 0:
                print("ERR-02 [Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0!")
                continue
            break
        except ValueError:
            print("ERR-02 [Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0!")

    orders_list.append({
        'id': order_id,
        'name': agent_name,
        'price': int(price) if price.is_integer() else price,
        'status': 'Unpaid'
    })
    print(f"[Thành công]: Đã thêm mới đơn hàng {order_id} thành công!")


def update_payment_status(orders_list):
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    order_id = input("Nhập mã đơn hàng cần tìm: ").strip()
    
    found_order = None
    for order in orders_list:
        if order['id'] == order_id:
            found_order = order
            break
            
    if not found_order:
        print(f"ERR-03 [Lỗi]: Không tìm thấy đơn hàng nào có mã {order_id}!")
        return
        
    if found_order['status'] == 'Paid':
        print("ERR-04 [Lỗi]: Đơn hàng này đã được thanh toán trước đó!")
        return
        
    found_order['status'] = 'Paid'
    print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN.")


def calculate_financials(orders_list):
    total_revenue = 0
    for order in orders_list:
        if order['status'] == 'Paid':
            total_revenue += order['price']
            
    discount_percentage = 0.05 if total_revenue >= 100000000 else 0.0
    discount_amount = total_revenue * discount_percentage
    
    return (total_revenue, discount_percentage, discount_amount)


orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]

while True:
    print("\n" + "="*50)
    print("HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ".center(50))
    print("="*50)
    print("1. Xem danh sách đơn hàng")
    print("2. Tạo mới đơn hàng (Check-in)")
    print("3. CẬp nhật trạng thái thanh toán")
    print("4. Tính tổng doanh thu và chiết khấu")
    print("5. Thoát chương trình")
    print("="*50)
    
    choice_str = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    try:
        choice = int(choice_str)
        if choice < 1 or choice > 5:
            print("ERR-05 [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")
            continue
    except ValueError:
        print("ERR-05 [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")
        continue
        
    if choice == 1:
        show_orders(orders)
        
    elif choice == 2:
        create_order(orders)
        
    elif choice == 3:
        update_payment_status(orders)
        
    elif choice == 4:
        print("\n--- BÁO CÁO DOANH THU & CHIẾT KHẤU ---")
        total_rev, discount_pct, discount_amt = calculate_financials(orders)
        print(f"Tổng doanh thu thực tế:     {total_rev:,.0f} VND")
        print(f"Mức chiết khấu áp dụng:     {discount_pct * 100:.0f}%")
        print(f"Số tiền chiết khấu:         {discount_amt:,.0f} VND")
        print(f"Doanh thu thuần cuối cùng:  {(total_rev - discount_amt):,.0f} VND")
        
    elif choice == 5:
        print("\nKết thúc phiên làm việc. Hệ thống đã đóng!")
        break