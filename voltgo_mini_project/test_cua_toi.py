from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong


def test_linked_queue_rong_va_lay_het():
    q = LinkedQueue()
    assert q.is_empty()
    try:
        q.dequeue()
        assert False
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    q.enqueue("A")
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None
    q.enqueue("B")
    assert q.to_list() == ["B"]


def test_linked_queue_roi_hang_moi_vi_tri():
    q = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A")
    assert q.roi_hang("C")
    assert q.roi_hang("D")
    assert q.to_list() == ["B"]
    assert q.roi_hang("B")
    assert q.head is None and q.tail is None and q.size() == 0
    assert not q.roi_hang("X")


def test_linked_stack():
    s = LinkedStack()
    s.push("A")
    s.push("B")
    assert s.peek() == "B"
    assert s.pop() == "B"
    assert s.pop() == "A"
    try:
        s.pop()
        assert False
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"
    s.push("C")
    s.clear()
    assert s.size() == 0


def test_lich_dat_huy_va_hoan_tac_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.huy_lich("51K-111.11")
    assert lich.ds_lich == ["51K-222.22"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-222.22"]


def test_lich_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    assert lich.hoan_tac() == "51K-111.11"
    lich.dat_lich("51K-222.22")
    assert lich.lam_lai() is None


def test_tram_sac_uu_tien_va_xen_ke():
    tram = TramSac()
    for bien_so in ["51K-001.01", "51K-002.02", "51K-003.03", "51K-004.04"]:
        tram.xe_den(bien_so, "10")
    tram.xe_den("51K-101.01", "50")
    tram.xe_den("51K-102.02", "80")
    assert [tram.goi_xe() for _ in range(6)] == [
        "51K-001.01", "51K-002.02", "51K-003.03",
        "51K-101.01", "51K-004.04", "51K-102.02"
    ]


def test_tien_sac_bang_gia_mac_dinh():
    assert tien_sac(35) == 137500
    assert tien_sac(10) == 35000
    assert tien_sac(30) == 115000


def test_bo_phien_xong_khong_sua_dau_vao():
    ds = [
        {"ma": 1, "trang_thai": "xong"},
        {"ma": 2, "trang_thai": "dang_sac"},
        {"ma": 3, "trang_thai": "cho"}
    ]
    ban_dau = [x.copy() for x in ds]
    assert bo_phien_xong(ds) == ds[1:]
    assert ds == ban_dau
