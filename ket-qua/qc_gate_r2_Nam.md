# Cổng QC vòng 2 của Nam

Đối chiếu ảnh camera và Top trên cả 6 frame của mỗi phần, theo dải ≤30 m và >30 đến 50 m. Các ca được xác nhận và chỉnh sửa có bằng chứng theo ID trước kiểm trong [audit vòng 2](audit_log_r2.csv). Ảnh và LiDAR dùng để đối chiếu lưu trên máy.

## L3 · K1 bàn giao Quang

Lượt kiểm dùng [bản T của Thủy](snapshots/r2_L3_T.csv) từ `thuy@e44f9bf`. So với K2 vòng 1, bản T đưa trở lại 4 hộp ma và bỏ 11 hộp đã xác nhận. K1 đối chiếu lại, xóa 4 hộp ma, khôi phục 11 hộp và căn lại 2 hộp Truck. Giữ Cyclist `3737` Thủy gán mới và giữ các chỉnh hướng của Thủy ở `3546`, `3557`.

Bản [K1 L3](snapshots/r2_L3_K1.csv) có 77 hộp. Script phát 21 cờ trước kiểm và 18 cờ sau kiểm. Bốn cờ gắn với hai hộp ma hết sau khi xóa. Việc khôi phục `3465` phát sinh một cờ đáy.

| Mã | Hộp còn cờ | Lý do giữ hoặc cần kiểm lại |
| --- | --- | --- |
| E6 | 3432, 3441, 3516, 3531, 3546, 3564 | Ảnh có xe tại vùng chiếu. Đối chiếu thêm lớp sâu với xe phía trước ở 3432 và 3564 khi khó tách đầy đủ biên. |
| E2 | 3441, 3530, 3531, 3546, 3551 | Mặt nền sát các cụm điểm cho chênh đáy xấp xỉ 0,05–0,30 m. Giữ hộp và rà lại ca sát vỉa hoặc sát ngưỡng bằng Side. |
| E2 | 3461, 3465, 3466, 3520, 3555, 3564 | Bụi cây, xe đi trước hoặc khoảng cách che phần thấp của vật. Chưa có mặt đỡ đủ chắc để đổi đáy. |
| E3 | 3565 | Cam01 thấy người bị che một phần. Cụm 29 điểm chưa đủ căn cứ để xác nhận chiều bị lệch. |

Ở lượt K2, Quang cần xem thêm lớp của van `3551` và tình trạng che khuất của Cyclist `3737`.

## L4 · K2

Lượt kiểm dùng [bản K1 của Đức](snapshots/r2_L4_K1.csv) từ `duc@061c3ff`. [Bản T của Quang](snapshots/r2_L4_T.csv) từ `quang@19e51cb` trùng bản T vòng 1. K2 đối chiếu lại với K2 vòng 1 và ảnh, LiDAR để phục hồi các sửa có căn cứ. Hộp `726` Đức đã thêm khớp xe `595` vòng 1. K2 giữ hộp `726` và bật `occluded` vì dải cây che phần dưới xe.

Bản [K2 L4](snapshots/r2_L4_K2.csv) có 66 hộp. K2 khôi phục 3 hộp thiếu, chỉnh lớp hoặc hình học cho 4 hộp, bật `occluded` cho 10 hộp. Số cờ giảm từ 29 xuống 25. Năm cờ hết sau khi chỉnh 671, 673, 706 và 715. Hộp khôi phục 728 có thêm một cờ E3.

| Mã | Hộp còn cờ | Lý do giữ hoặc cần kiểm lại |
| --- | --- | --- |
| E6 | 662, 666, 669, 676, 690, 694, 695, 704, 710, 711, 713, 714 | Ảnh cho thấy xe hoặc một phần xe trong hình chiếu. Các hộp sau lan can, bụi cây hoặc xe đứng trước cần đối chiếu độ sâu nếu rà tiếp. Riêng 710 bị cây che nhiều, giữ để phân xử theo R-4N-02. |
| E2 | 666, 690, 703 | Dải nền gần nhất cho chênh đáy khoảng 0,23–0,26 m, dưới ngưỡng 0,30 m. |
| E2 | 676, 688, 695, 702, 710, 711, 712, 713, 721 | Mặt đỡ khuất, bị lẫn lan can hoặc nằm sau dải cây. Chênh lệch nền ước lượng cần được xác minh tại vị trí vật trước khi đổi đáy. |
| E3 | 728 | Cam09 thấy xe sáng màu sau xe đỏ. Giữ hộp đã khôi phục, cần xác định mép trên và lớp van khi đủ góc nhìn. |

Giữ chiều dài hiện có của Truck `715` để phân xử khi xác định được mép sau thùng. Các cờ còn lại được ghi theo kết quả sàng lọc của script.
