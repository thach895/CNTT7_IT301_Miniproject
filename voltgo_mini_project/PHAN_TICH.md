# PHÂN TÍCH – VOLTGO STATION

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc | Độ phức tạp chính | Lý do |
|---|---|---|---|
| Hàng ưu tiên, hàng thường | LinkedQueue tự cài bằng Node | enqueue O(1), dequeue O(1), roi_hang O(n) | Phù hợp FIFO; không dùng list/deque bên trong |
| Lịch sử thao tác | LinkedStack tự cài bằng Node | push/pop/peek O(1) | Lưu thao tác gần nhất để Hoàn tác |
| Danh sách lịch sạc | list | thêm cuối O(1) trung bình, tìm/xóa O(n) | Cần giữ thứ tự và khôi phục theo vị trí |
| Làm lại | LinkedStack tự cài | push/pop O(1) | Lấy thao tác vừa hoàn tác |
| 5 xe vừa gọi | deque(maxlen=5) | append O(1) | Tự loại xe cũ nhất khi vượt quá 5 phần tử |

## 2. Big-O các phương thức

- `LinkedQueue.enqueue`, `dequeue`, `peek`, `size`: O(1).
- `LinkedQueue.roi_hang`, `to_list`: O(n).
- `LinkedStack.push`, `pop`, `peek`, `size`, `clear`: O(1).
- `LichSac.dat_lich`, `huy_lich`, `hoan_tac`, `lam_lai`: O(n) trong trường hợp cần tìm/chèn/xóa trên list.
- `TramSac.xe_den`: O(n) do kiểm tra xe trùng trong hai hàng.
- `TramSac.goi_xe`: O(1), `so_xe_cho`: O(1), `roi_hang`: O(n).
- `tien_sac`: O(b), với b là số bậc giá; độ sâu đệ quy O(b).
- `bo_phien_xong`: O(n), tạo list kết quả mới.

## 3. Đo hiệu năng FR-09

Chạy trong thư mục dự án:

```bash
python do_hieu_nang.py
```

Hoặc gọi `do_goi_het([20000, 40000, 80000])` từ Python. Số đo phụ thuộc CPU, hệ điều hành và tải máy; cần ghi số đo thực tế trên máy chạy bài, không dùng số liệu giả định.

Khi n tăng gấp đôi, `list.pop(0)` thường tăng gần bốn lần do phải dịch chuyển phần tử; LinkedQueue và deque có tổng thời gian lấy hết tăng gần hai lần vì mỗi lần lấy là O(1). Kết quả thực tế có thể dao động.

## 4. Giới hạn thông tin về các hàm AI

Tài liệu SRS yêu cầu đánh giá ba hàm `ai_*` có sẵn trong `ai_thong_ke.py`, nhưng tài liệu được cung cấp không nêu tên, chữ ký hoặc mã nguồn của ba hàm đó. Vì vậy không thể kết luận giữ/sửa/loại bỏ một cách có căn cứ nếu chưa có starter-kit. Module hiện thực phần được mô tả rõ là `bo_phien_xong(ds_phien)`.
