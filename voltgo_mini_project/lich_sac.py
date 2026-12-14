"""Quản lý lịch sạc và chức năng Hoàn tác/Làm lại."""

from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def _ton_tai(self, bien_so):
        return bien_so in self.ds_lich

    def _xoa_lam_lai(self):
        self._lam_lai.clear()

    def dat_lich(self, bien_so):
        if self._ton_tai(bien_so):
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._xoa_lam_lai()
        return True

    def huy_lich(self, bien_so):
        if not self._ton_tai(bien_so):
            return False
        vi_tri = self.ds_lich.index(bien_so)
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy", bien_so, vi_tri))
        self._xoa_lam_lai()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None

        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]

        if loai == "dat":
            # Hoàn tác đặt lịch: bỏ biển số vừa thêm.
            self.ds_lich.remove(bien_so)
        else:
            # Hoàn tác hủy lịch: khôi phục đúng vị trí ban đầu.
            vi_tri = thao_tac[2]
            self.ds_lich.insert(vi_tri, bien_so)

        self._lam_lai.push(thao_tac)
        return bien_so

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None

        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]

        if loai == "dat":
            self.ds_lich.append(bien_so)
        else:
            # Thực hiện lại thao tác hủy, giữ thông tin vị trí trong lịch sử.
            if bien_so in self.ds_lich:
                vi_tri = self.ds_lich.index(bien_so)
                self.ds_lich.pop(vi_tri)
                thao_tac = ("huy", bien_so, vi_tri)

        self._lich_su.push(thao_tac)
        return bien_so
