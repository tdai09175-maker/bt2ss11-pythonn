product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print('===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====')
    print('1. Hiển thị danh sách sản phẩm');
    print('2. Thêm sản phẩm mới');
    print('3. Cập nhật thông tin sản phẩm');
    print('4. Xóa sản phẩm theo mã');
    print('5. Thoát chương trình')
    
    choice = input('Nhập lựa chọn của bạn:');

    match choice:
        case '1':
            if len(product_list) == ' ':
                print("Danh sách trống");
            else:
                for i in range(0,len(product_list)):
                    print(f'{i+1}. Mã SP: {product_list[i]['product_id']} | Tên: {product_list[i]['product_name']:<10} | Giá : {product_list[i]['price']} | Số lượng : {product_list[i]['quantity']}')
        
        case '2':
            flag=False;
            new_product_id = input('Bạn hãy nhập mã sản phẩm:').strip().upper();
            name_product = input('Nhập tên sản phẩm thêm vào:');
            new_price = input('Bạn hãy nhập giá của sản phẩm:');
            new_quantity = input('Hãy nhập số lượng sản phẩm:');

            for i in range(0,len(product_list)):
                if new_product_id == product_list[i]['product_id']:
                    flag=True;
                    print('Trùng mã sản phẩm');
                    break;
                if (not new_price.isdigit() or int(new_price) < 0):
                    print('Số tiền không được âm');
                    break;
                if(not new_quantity.isdigit() or int(new_quantity) < 0):
                    print('Số lượng không được âm.');
                    break;
            else:
                    new_product={
                        'product_id': new_product_id,
                        'product_name':name_product,
                        'price': int(new_price),
                        'quantity': int(new_quantity)
                    }

                    product_list.append(new_product)
                    print('Thêm sản phẩm thành công')

        case '3':

            search_id = input('Nhập mã thông tin cần nhập:').strip().upper();
            flag = False;
            for i in range(0,len(product_list)):
                if search_id == product_list[i]['product_id']:
                    flag= True;
                    new_name_product = input('Nhập tên mới:');
                    new_price_product = input('Nhập giá mới:');
                    new_quantity_product = input('Nhập số lượng mới:')
                    product_list[i]['product_name'] = new_name_product;
                    product_list[i]['price']= int(new_price_product);
                    product_list[i]['quantity']= int(new_quantity_product);
                    print('Cập nhập thành công')
                    break;
            else:
                print('Không tìm thấy sản phẩm');

        case '4':
            delete_id = input('Bạn hãy nhập id cần xóa:').strip().upper();
            flag= False;
            for i in range(0,len(product_list)):
                if delete_id == product_list[i]['product_id']:
                    flag=True;
                    product_list.pop(i);    
                    print('Xóa thành công');
                    break;
            else:
                print('Không tìm thấy mã');

        case '5':
            break;

        case _:
            print('Lỗi đăng nhập.')
            break;