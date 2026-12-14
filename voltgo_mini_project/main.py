"""Giao diện menu dòng lệnh VoltGo Station."""

from lich_sac import LichSac
from tram_sac import TramSac, chuan_hoa_bien_so
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


def _doc_so_nguyen(thong_bao):
    return input(thong_bao).strip()


def _in_danh_sach(ds):
    return ", ".join(ds) if ds else "trống"


def main():
    tram = TramSac()
    lich = LichSac()

    print("===== VOLTGO - QUẢN LÝ TRẠM SẠC =====")
    print("1. Xe đến trạm")
    print("2. Gọi xe vào trụ sạc")
    print("3. Xe rời hàng chờ")
    print("4. Xem hàng chờ")
    print("5. Đặt lịch sạc")
    print("6. Huỷ lịch sạc")
    print("7. Hoàn tác lịch")
    print("8. Làm lại lịch")
    print("9. Tính tiền sạc")
    print("10. Đo hiệu năng")
    print("0. Thoát")

    while True:
        print()
        lua_chon = input("Chọn chức năng (0-10): ").strip()

        try:
            if lua_chon == "1":
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bien_so_chuan = tram.xe_den(bien_so, pin)
                ten_hang = "ưu tiên" if loai == "uu_tien" else "thường"
                print(f"Đã xếp {bien_so_chuan} vào hàng {ten_hang}.")

            elif lua_chon == "2":
                bien_so = tram.goi_xe()
                if bien_so is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bien_so} vào trụ sạc.")

            elif lua_chon == "3":
                bien_so = input("Biển số: ")
                if tram.roi_hang(bien_so):
                    print(f"Xe {chuan_hoa_bien_so(bien_so)} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")

            elif lua_chon == "4":
                uu_tien, thuong = tram.so_xe_cho()
                print(f"Ưu tiên ({uu_tien}): {_in_danh_sach(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({thuong}): {_in_danh_sach(tram.hang_thuong.to_list())}")
                print(f"Vừa gọi: {_in_danh_sach(list(tram.gan_day))}")

            elif lua_chon == "5":
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bien_so)
                print(f"Đã đặt lịch cho {bien_so}.")
                print(f"Lịch sạc: {_in_danh_sach(lich.ds_lich)}")

            elif lua_chon == "6":
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bien_so):
                    print(f"Đã huỷ lịch của {bien_so}.")
                    print(f"Lịch sạc: {_in_danh_sach(lich.ds_lich)}")
                else:
                    print("Lỗi: Không có lịch của xe này")

            elif lua_chon == "7":
                bien_so = lich.hoan_tac()
                if bien_so is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bien_so}.")
                    print(f"Lịch sạc: {_in_danh_sach(lich.ds_lich)}")

            elif lua_chon == "8":
                bien_so = lich.lam_lai()
                if bien_so is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bien_so}.")
                    print(f"Lịch sạc: {_in_danh_sach(lich.ds_lich)}")

            elif lua_chon == "9":
                raw = input("Số kWh: ").strip()
                try:
                    kwh = int(raw)
                    if str(kwh) != raw or not 1 <= kwh <= 200:
                        raise ValueError
                    so_tien = tien_sac(kwh)
                    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(so_tien)}đ")
                except ValueError:
                    print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")

            elif lua_chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for dong in do_goi_het([20000, 40000, 80000]):
                    print(f"{dong[0]} | {dong[1]} | {dong[2]} | {dong[3]}")

            elif lua_chon == "0":
                print("Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        except ValueError as loi:
            print(f"Lỗi: {loi}")

        print()


if __name__ == "__main__":
    main()
