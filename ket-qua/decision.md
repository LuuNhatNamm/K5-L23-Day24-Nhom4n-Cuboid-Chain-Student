# Phiếu QC5 · Nhóm 4n

**Quyết định đề xuất cho bản khóa QC5 · Rework.** Đã rà đủ 60 hộp và 5 frame. Mẫu có ít nhất 4 lỗi chính trên 60 hộp (6,67%), vượt ngưỡng 5%. Lưu Nhật Nam điều phối và ký sau khi đối chiếu hai nhật ký.

## Bản dùng để chuẩn bị QC5

Lô v1 gồm 275 cuboid trong bốn snapshot K2 vòng 2 trên đúng 24 frame. Bản khóa nằm ở commit `904ce4ef20a9475888c197c60e99d17ce901a345`. Dùng cùng bản v1 khi đối chiếu Gold. Bảng ghi commit bàn giao của từng tệp và SHA-256 sau khi chuẩn hóa xuống dòng LF.

| Tệp | Commit nguồn | SHA-256 (LF) |
| --- | --- | --- |
| [r2_L1_K2.csv](snapshots/r2_L1_K2.csv) | `a306e1fd3513c82054e90d99d0985beee94b440c` | `a921f77ff807b8daafb66d0f85cd9c879584d6aa352935f177a0407563f856e5` |
| [r2_L2_K2.csv](snapshots/r2_L2_K2.csv) | `d58298a23b6f955015468aa38eaa1ebb72c8668d` | `b9b078ffc27e0f5aef216975f772a1b44c7693cebc111f0fc6839c8058fc29a3` |
| [r2_L3_K2.csv](snapshots/r2_L3_K2.csv) | `6cc8d6c4ecd9f519a0fd9004eb0c80ad934ed24b` | `29e042f17ab05634d80caecadda49dd854e8dedd7cdb660dd2b30306aa93c01f` |
| [r2_L4_K2.csv](snapshots/r2_L4_K2.csv) | `5355fc96f05f21843ca7152af1ac4f33b55525b5` | `f272ffbf0909eae7da274773ff06b748e96dd492c0be96060184814fdb324137` |
| [guideline_v1.md](guideline_v1.md) | `5355fc96f05f21843ca7152af1ac4f33b55525b5` | `f8cb3994927da0e65c190968693a518f5e1393bfd80ceb1eb1f4607e587d73ae` |
| [schedule_r2.csv](schedule_r2.csv) | `5355fc96f05f21843ca7152af1ac4f33b55525b5` | `27a29bbe7b05dff0ddfec4b68bfe5372e1dabaff672e5f66576f8311098f4150` |

## Mẫu và phân công

Mẫu có 60 cuboid, mỗi lát 15 hộp gồm 10 hộp ở ≤30 m và 5 hộp ở >30 đến 50 m. Tổng cộng có 8 hộp Truck hoặc Bus. Khoảng cách là `hypot(x, y)` tính từ LiDAR.

Theo xác nhận của Nam ngày 11/12/2026, Coach giao nhóm tự xác minh frame khó. Nhóm chọn **L2 `s01f50`** vì có hai hộp từng chỉnh đáy qua K2 và nhiều xe che nhau. Đã kiểm đủ sáu hộp `623`, `624`, `626`, `628`, `632`, `635`. Lượt quét còn rà riêng hộp `634` và xác nhận xe gần che thân dưới, phù hợp với `occluded=1`.

Để tái lập theo Python 3.13, lọc K2 trong 50 m, sắp theo mã frame rồi ID số và dùng `random.Random(f"{3895380092}:{lat}")` cho từng lát. Bốc 6 hộp ở `s01f50` cho L2, bốc một Truck hoặc Bus mỗi lát, sau đó bốc bù nhóm gần rồi nhóm xa. Loại khỏi phần bốc bù các hộp đã lấy và các hộp L2 còn lại ở `s01f50`.

| Lát | Người được phân công QC5 | Hộp cần kiểm | Frame cần quét |
| --- | --- | ---: | --- |
| L1 | Nguyễn Mạnh Quang | 15 | `s01f32` (5 hộp) |
| L2 | Lưu Nhật Nam | 15 | `s05f55` (2 hộp), `s01f50` (frame khó, 17 hộp) |
| L3 | Lê Hoàng Đức | 15 | `s01f19` (9 hộp) |
| L4 | Trần Hữu Thủy | 15 | `s03f32` (3 hộp) |

[Nhật ký mẫu hộp](qc5.csv) · [Nhật ký quét frame](qc5-frames.csv)

`checks.py` trả 69 cờ trên 275 hộp K2. Trong mẫu QC5 có 14 hộp mang ít nhất một cờ, lần lượt 2, 4, 2 và 6 hộp ở L1–L4. Người kiểm xác minh từng cờ trên ảnh và LiDAR trước khi ghi lỗi. L2 `s01f50` còn cờ E6 ở hộp `635`.

## Kết quả rà cả lô

| Lát | Hộp đã rà | Đạt | Lỗi nhẹ đã thấy | Lỗi chính đã thấy | Chờ kết luận hộp | Có nội dung cần phân xử |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | 15 | 9 | 5 | 0 | 1 | 2 |
| L2 | 15 | 2 | 11 | 2 | 0 | 1 |
| L3 | 15 | 7 | 6 | 1 | 1 | 2 |
| L4 | 15 | 7 | 5 | 1 | 2 | 4 |
| **Tổng** | **60** | **25** | **27** | **4** | **4** | **9** |

Trong 9 hộp cần phân xử, 4 hộp đang chờ kết luận đạt/sai và 5 hộp đã thấy lỗi nhẹ nhưng còn một mục cần xác minh. Bốn lỗi chính gồm E2 ở `s05f16 #644`, `s01f19 #3465`, `s03f08 #676` và E4 ở `s05f16 #657`. Các phát hiện L1, L3 và L4 có bằng chứng để người được phân công đối chiếu.

Đã rà đủ 5 frame. Hai frame có phát hiện E5 chính gồm `s01f19` (Car phía sau dải cây, khoảng 30,3 m) và `s03f32` (Pedestrian bên vỉa, khoảng 38,6 m). Tỷ lệ frame có E5 quan sát được là **2/5**. Các ca E5 được ghi riêng trong phiếu quét frame. [Mẫu hộp](qc5.csv) · [Phiếu quét frame](qc5-frames.csv)

## Kết quả kiểm L2

- **Mẫu hộp** 2/15 đạt, 11/15 có lỗi nhẹ E8, 2/15 có lỗi chính, 0/15 có lỗi nặng đã xác minh. Hai lỗi chính là đáy cao khoảng 0,33 m ở `s05f16` hộp `644` (E2) và gán xe tải ben thành Bus ở hộp `657` (E4).
- **Ca chờ phân xử** Hộp `649` ở `s05f16` có E8 đã xác minh. E2 còn chờ vì số đo nền của script rơi vào vùng dải cây, chưa thấy mặt đỡ dưới xe. Hộp `635` ở `s01f50` có mái xe rõ trên Cam03/Cam01 và 25 điểm LiDAR trong hộp. Ca này giữ hộp và ghi E8 vì thân dưới bị che.
- **Quét frame** Đã quét `s01f50` và `s05f55` theo hai dải khoảng cách, chưa xác minh lỗi E5 ở cả hai frame (0/2). Ghi thêm E4 ngoài mẫu ở `s05f55`, hộp `660`, vì van chở hàng đang gán Car. Ca `660` nằm ngoài mẫu số 60 hộp.
- **Tỷ lệ lỗi chính riêng L2** 2/15 hộp đã kiểm, khoảng 13,3%. [Kết quả từng hộp](qc5.csv) · [Kết quả quét frame](qc5-frames.csv)

## Bản sửa sau QC5

Bản sửa thử lưu tại máy nhóm, có 277 hộp. Đã chỉnh đáy ba hộp E2, đổi hai lớp gồm `#657` trong mẫu và `#660` ngoài mẫu, bổ sung một Car ở L3 và một Pedestrian ở L4. Sau khi đổi `#657` sang Truck, script gắn cờ chiều rộng. Đã đo lại và chỉnh rộng từ 3,313 m xuống 2,980 m, giữ đủ 853 điểm gốc. Tổng số cờ script trên bốn lát giảm từ 69 còn 65. Bản sửa dùng để kiểm lại trước khi nhóm chọn mốc nộp và đối chiếu Gold.

## Khi chốt quyết định

- Người kiểm ghi đạt/sai sau khi xem nhãn, ảnh và LiDAR. Mỗi hộp sai chỉ tính theo mức cao nhất đã xác minh.
- Khi quét frame, ghi bằng chứng làm căn cứ cho E5. E5 ở ≤30 m là lỗi nặng, ở >30 đến 50 m là lỗi chính. Báo riêng số frame có E5 trên tổng số frame đã quét.
- **Rework** khi có lỗi nặng đã xác minh, hoặc tỷ lệ lỗi chính của mẫu đã kiểm vượt 5% sau khi đủ hạn ngạch. **Hold** khi hồ sơ thiếu thông tin, thiếu hạn ngạch, quét chưa đủ hoặc còn ca chờ phân xử. **Release** khi đã hoàn tất phạm vi và đạt ngưỡng theo thứ tự trong quy định lab. [Quy định QC5](../docs/lab-day24.html#khuon-qc5)
- Người ký quyết định sau nghiệm thu · Lưu Nhật Nam. Ngày ký và kết quả cuối chờ QC5.
