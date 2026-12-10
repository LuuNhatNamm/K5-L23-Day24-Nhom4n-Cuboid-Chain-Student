# Guideline v0 · Cuboid Day 24 · Nhóm 4n

Áp dụng cho vòng 1 (T → K1 → K2), 24 frame VF của L1–L4. Mỗi vật dùng một cuboid **Shape** trong bán kính ngang `√(x² + y²) ≤ 50 m` tính theo tâm hộp. Trục x sang trái, y ra sau, z hướng lên. Tọa độ và kích thước tính bằng mét, yaw tính từ +x ngược chiều kim đồng hồ theo radian. Kiểm Perspective, Top, Side, Front và camera.

| Rule ID | Cách gán và kiểm | Mã lỗi và mức |
| --- | --- | --- |
| [R-4N-01] | Bật `occluded` khi vật bị vật khác che một phần. Bao cả phần bị che có thể suy ra từ điểm LiDAR và camera. Kiểm xem phần mất điểm có nằm sau vật che trong hướng nhìn. | **E8 nhẹ** nếu bật/tắt sai. |
| [R-4N-02] | Vật thưa điểm vẫn gán khi quan sát được khoảng **15–20%** thể tích trở lên. Dưới 15%, chỉ gán nếu camera cho thấy rõ vật và có mốc LiDAR để đặt hộp. Hộp có **<5 điểm** cần rà lại. Thiếu căn cứ thì ghi `LOW_VISIBILITY` và chuyển phân xử. | **E6 chính** khi xác minh hộp không có vật thật. |
| [R-4N-03] | Ở Top, căn yaw theo hướng di chuyển hoặc đầu xe khi đứng yên. Dùng camera để nhận đầu/đuôi. Với Pedestrian, theo hướng đi hoặc hướng mặt khi đứng yên. Đo góc lệch nhỏ nhất trên vòng 360°. | **E1 chính** khi >30° đến 90°, **nặng** khi >90°. |
| [R-4N-04] | Căn `z − h/2` chạm mặt đường ngay dưới vật, kiểm ở Side và Front. Xác minh mặt đường tại chỗ, nhất là ở dốc hoặc sát vỉa. | **E2 chính** nếu đáy cao hoặc thấp hơn mặt đường **>0,30 m**. |
| [R-4N-05] | **Car** gồm xe con, SUV, van chở người. **Truck** gồm bán tải (kể cả thùng có nắp), van chở hàng và xe tải. Vẽ rơ-moóc riêng. **Bus** gồm xe buýt và xe khách. Người dắt xe là **Pedestrian**, người đang ngồi/lái xe hai bánh là **Cyclist** (một hộp bao cả người và xe). Van khó phân biệt thì kiểm hàng ghế, cửa kính và khoang hàng, rồi chuyển phân xử nếu còn mơ hồ. | **E4 chính** khi sai lớp, **nặng** nếu nhầm Pedestrian ↔ Cyclist. |
| [R-4N-06] | Căn sát sáu mặt theo cụm điểm của vật. Đối chiếu dài, rộng, cao với Bảng 4.3 Day 13 theo loại xe. Kiểm lại tâm ở Top nếu lệch ngang **>0,30 m**. | **E3 chính** nếu một chiều lệch **>15%** so với vật hoặc ngoài dải tham chiếu phù hợp. **E7 chính** nếu xác minh lệch tâm. |
| [R-4N-07] | Quét cả frame bằng LiDAR và camera để tìm vật thuộc năm lớp đủ căn cứ theo R-4N-02 mà chưa có hộp. Với Cyclist, xe hai bánh dựng trống nằm ngoài phạm vi gán. | **E5 nặng** ở **≤30 m**, **chính** ở **>30 đến 50 m**. |

K1/K2 ghi mỗi lỗi một dòng trong `audit_log_r1.csv` với frame, ID hộp trước lượt kiểm (hoặc vị trí nếu thiếu hộp), mức lỗi, thao tác và bằng chứng kèm Rule ID. Ca chưa đủ căn cứ ghi `da_sua=khong` và chuyển phân xử. [Quy trình T1–T3 và mã lỗi Day 24](../docs/lab-day24.html#nhiem-vu)
