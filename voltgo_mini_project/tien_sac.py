"""Tính tiền sạc theo bậc bằng đệ quy."""

BANG_GIA = [
    (10, 3500),
    (20, 4000),
    (None, 4500),
]


def tien_sac(kwh, bang_gia=BANG_GIA):
    if isinstance(kwh, bool) or not isinstance(kwh, int) or kwh < 0:
        raise ValueError("Số kWh phải là số nguyên không âm")

    if not isinstance(bang_gia, (list, tuple)) or not bang_gia:
        raise ValueError("Bảng giá không hợp lệ")

    def tinh_tiep(con_lai, bac):
        if con_lai == 0:
            return 0
        if bac >= len(bang_gia):
            raise ValueError("Bảng giá không có bậc cuối")

        gioi_han, don_gia = bang_gia[bac]
        if not isinstance(don_gia, (int, float)) or don_gia < 0:
            raise ValueError("Đơn giá không hợp lệ")

        if gioi_han is None:
            return con_lai * don_gia

        if not isinstance(gioi_han, int) or gioi_han <= 0:
            raise ValueError("Số kWh mỗi bậc không hợp lệ")

        dung_bac_nay = min(con_lai, gioi_han)
        return dung_bac_nay * don_gia + tinh_tiep(
            con_lai - dung_bac_nay, bac + 1
        )

    return tinh_tiep(kwh, 0)


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".")
