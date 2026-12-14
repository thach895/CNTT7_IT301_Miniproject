"""Các hàm xử lý dữ liệu phiên sạc.

Các hàm ai_* trong starter-kit không có trong tài liệu SRS được cung cấp,
vì vậy module này không tự giả định chữ ký của những hàm đó.
"""


def bo_phien_xong(ds_phien):
    """Trả về list mới gồm các phiên chưa có trạng thái 'xong'."""
    return [phien for phien in ds_phien
            if phien.get("trang_thai") != "xong"]
