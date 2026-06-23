import os

def create_log_dir(dir_name):
    """
    Kiểm tra an toàn nếu thư mục chưa tồn tại mới tiến hành tạo,
    tránh gây ra lỗi FileExistsError khi chạy lại lần 2
    """
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        return True
    return False