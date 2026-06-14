import os


def create_log_dir(dir_name):
    """Tạo thư mục log nếu chưa tồn tại, tránh FileExistsError."""
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)
        return True
    return False