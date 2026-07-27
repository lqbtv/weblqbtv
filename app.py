
from flask import Flask, render_template

# Khởi tạo ứng dụng Flask
app = Flask(__name__)

# Định tuyến (Routing) cho trang chủ (URL: /)
@app.route('/')
def home():
    # Dữ liệu được xử lý bằng Python
    page_title = "Trang Web Python Đầu Tiên"
    
    # Một dictionary chứa thông tin người dùng
    user_info = {
        "name": "Nhà phát triển",
        "message": "Chào mừng bạn đến với sự kết hợp giữa Python và HTML!"
    }
    
    # Hàm render_template tự động tìm file index.html trong thư mục 'templates'
    # Các biến 'title' và 'user' sẽ được gửi thẳng vào file HTML
    return render_template('index.html', title=page_title, user=user_info)

# Khởi chạy server khi chạy trực tiếp file này
if __name__ == '__main__':
    # Chế độ debug=True giúp server tự động cập nhật khi bạn lưu file mới
    app.run(debug=True)
