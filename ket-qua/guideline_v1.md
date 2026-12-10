# Guideline v1 · Cuboid Day 24 · Nhóm 4n

Áp dụng cho T → K1 → K2 vòng 2 trên 24 frame của [lịch vòng 2](schedule_r2.csv). Lượt T mở từ bản K2 vòng 1 của phần tương ứng. Gán một cuboid **Shape** cho mỗi vật đủ điều kiện trong bán kính ngang 50 m tính theo tâm. Trục x sang trái, y ra sau, z lên trên. Kích thước tính bằng mét, yaw tính bằng radian từ +x ngược chiều kim đồng hồ. Kiểm Perspective, Top, Side, Front và camera.

| Rule ID | Cách gán và kiểm | Mã lỗi và mức |
| --- | --- | --- |
| R-4N-01 | Bật `occluded` khi vật bị vật khác che một phần. Bao phần bị che có thể suy ra từ ảnh và LiDAR. Trước khi chuyển task kiểm toàn bộ hộp đang bật `occluded` và đối chiếu mọi thay đổi sau chuyển. Nếu ID đổi, ghép theo frame, lớp và hình học. Mọi lần đổi thuộc tính phải ghi camera và vật che hoặc bằng chứng phần vật đã nhìn rõ. | E8 nhẹ. |
| R-4N-02 | Gán vật thưa điểm khi quan sát được khoảng 15–20% thể tích trở lên. Dưới 15%, cần thấy rõ vật trên ảnh và có mốc LiDAR. Với hộp dưới 5 điểm hoặc nằm trên cây, lan can, nền hay xe gắn cảm biến, kiểm ít nhất một ảnh và một view Top hoặc Side. Chỉ xóa khi cả hai nguồn xác nhận vị trí đó không có vật đúng lớp. Ghi số điểm và dấu hiệu. Ca thiếu căn cứ giữ hộp, ghi `LOW_VISIBILITY` và chuyển phân xử. | E6 chính khi xác minh hộp ma. |
| R-4N-03 | Căn yaw theo hướng đi, đầu xe khi đứng yên, hoặc hướng mặt của người đi bộ khi đứng yên. Dùng camera và đo góc lệch nhỏ nhất trên vòng 360°. | E1 chính khi >30° đến 90°, nặng khi >90°. |
| R-4N-04 | Căn đáy `z − h/2` theo mặt đỡ ngay dưới vật. Kiểm ở Side và Front, đặc biệt ở dốc hoặc sát vỉa. | E2 chính nếu chênh đáy >0,30 m. |
| R-4N-05 | Car gồm xe con, SUV và van chở người. Truck gồm bán tải, van chở hàng và xe tải. Vẽ rơ-moóc riêng. Bus gồm xe buýt và xe khách. Người dắt xe gán Pedestrian. Người đang ngồi/lái xe hai bánh gán Cyclist và một hộp bao cả người lẫn xe. Van khó phân lớp cần soi khoang hàng, hàng ghế và cửa kính. | E4 chính, nặng khi nhầm Pedestrian ↔ Cyclist. |
| R-4N-06 | Căn sáu mặt theo điểm của vật và dùng dải Day 13 để rà cờ. Khi gặp E3 hoặc hộp cắt thân vật, kiểm dài/rộng ở Top, cao ở Side và ít nhất một camera. Ghi chiều bị cờ, số đo mép và kích thước trước/sau khi chỉnh. Nếu vật che khuất làm thiếu mép, ghi lý do và chuyển phân xử. Với tâm nghi lệch trên 0,30 m, đối chiếu Top. | E3 chính khi xác nhận lệch >15% theo mép có căn cứ hoặc không phù hợp dải tham chiếu sau đối chiếu. E7 chính khi xác minh lệch tâm. |
| R-4N-07 | Trước mỗi lần bàn giao, quét Top và camera trên cả 6/6 frame theo dải ≤30 m và >30 đến 50 m. Ghi lớp, cự ly, ít nhất một camera và mốc LiDAR cho ứng viên thiếu hộp. Gán khi đủ căn cứ theo R-4N-02. Xe hai bánh dựng trống ngoài phạm vi. Ca thiếu căn cứ ghi `LOW_VISIBILITY` và chuyển phân xử. | E5 nặng ở ≤30 m, chính ở >30 đến 50 m. |

Sau mỗi lượt, lưu snapshot và chạy `checks.py`. Ghi tổng cờ, thao tác xử lý và lý do với từng cờ còn lại trước khi chuyền. K1/K2 ghi lỗi vào `audit_log_r2.csv` với ID hộp ở snapshot trước kiểm và cột `co_bi_script_co`. Ca thiếu hộp ghi vị trí và để trống ID trước kiểm.

## Changelog được Coach duyệt

| Đề xuất | Rule ID | Thay đổi áp dụng vòng 2 |
| --- | --- | --- |
| ĐX-01 | R-4N-07 | Quét đủ 6 frame theo hai dải và ghi camera, cự ly, mốc LiDAR cho ca thiếu. |
| ĐX-02 | R-4N-02 | Kiểm đồng thời ảnh và cụm điểm trước khi xóa hộp nghi là hộp ma. |
| ĐX-03 | R-4N-01 | Rà `occluded` trước và sau chuyển task và lưu căn cứ khi đổi thuộc tính. |
| ĐX-04 | R-4N-06 | Kiểm theo từng chiều của hộp và ghi các số đo trước/sau. |

[Phiếu thay đổi đã duyệt](cr_form.csv) · [Hướng dẫn T6](../ngay-24/lab-24.md#t4t6--sprint-và-cổng-qc)
