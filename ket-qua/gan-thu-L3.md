# Gán thử L3 · Thủy gửi Nam

Mình đã gán thử hai frame `s01f03` và `s01f19` trên task CVAT `41`. Bản nhãn gợi ý trước khi sửa nằm ở `ket-qua/snapshots/r0_L3.csv`, với 29 hộp ở `s01f03` và 28 hộp ở `s01f19`.

## Lỗi thấy khi gán thử và tiêu chí đề xuất cho v0

| Mã lỗi đã thấy | Ca đối chiếu từ hai snapshot | Tiêu chí đề xuất |
| --- | --- | --- |
| E4 · Sai lớp | `s01f03`, hộp #3440 đổi từ `Car` sang `Truck`. | Xem camera để kiểm kiểu thân xe. Nếu thấy rõ cabin và thùng chở hàng riêng, gán `Truck`. Nếu bị che và chưa phân biệt được, xem thêm camera rồi chuyển phân xử khi cần. |
| E5 · Thiếu vật | `s01f03` thêm hộp `Bus` #3594, tâm cách gốc LiDAR khoảng 38,4 m theo mặt phẳng XY. `s01f19` thêm hộp `Bus` #3593, khoảng 23,4 m theo cùng cách đo. | Quét cả vùng chưa có hộp. Nếu xe buýt trong 50 m có đủ điểm LiDAR hoặc thấy rõ trên camera mà chưa có hộp, ghi E5. Ở khoảng cách ≤30 m tính lỗi nặng, trên 30 m đến 50 m tính lỗi chính. |
| E1 · Sai hướng | Mức xoay giữa hai bản lưu ở `s01f03` là khoảng 178,5° cho #3433 và 179,8° cho #3440. Ở `s01f19`, #3466 xoay khoảng 56,1°. | Đối chiếu đầu xe trên camera với hướng cuboid. Lệch trên 30° đến 90° ghi lỗi chính, trên 90° ghi lỗi nặng. Ghi ID và bằng chứng trước khi chỉnh để có thể đối chiếu. |

## Số hộp trước và sau gán thử

- `s01f03`: 29 → 17 hộp. Có 3 ID mới và 15 ID cũ vắng mặt trong bản sau gán.
- `s01f19`: 28 → 7 hộp. Có 1 ID mới và 22 ID cũ vắng mặt trong bản sau gán.

Đối chiếu CSV xác nhận các thay đổi đã lưu. Các ID vắng mặt cần xem lại trên CVAT để xác định lý do xóa và tránh bỏ sót vật thật.
