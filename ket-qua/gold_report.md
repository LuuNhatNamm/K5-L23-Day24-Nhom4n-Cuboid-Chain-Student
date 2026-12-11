# Báo cáo đối chiếu Gold · Nhóm 4n · Day 24

**Trạng thái ngày 11/12/2026 · Chờ Coach công bố số liệu.** Điền kết quả Gold và hoàn tất ba nhận xét sau khi Coach chiếu bảng. Phần bằng chứng bên dưới lấy từ hồ sơ QC5, snapshot và audit của nhóm.

## Bản nhãn dùng để đối chiếu

Bản v1 khóa tại commit `904ce4ef20a9475888c197c60e99d17ce901a345`. Bốn snapshot K2 vòng 2 có 275 cuboid trên 24 frame. L1 có 67 hộp, L2 có 65, L3 có 77 và L4 có 66. [Phiếu QC5 và mã SHA-256](decision.md) · [Lịch vòng 2](schedule_r2.csv)

## Số liệu từ bảng Coach

| Lớp | Số hộp v1 của nhóm | Số hộp Gold | F1 |
| --- | ---: | --- | --- |
| Car | 220 | Chờ công bố | Chờ công bố |
| Truck | 9 | Chờ công bố | Chờ công bố |
| Bus | 6 | Chờ công bố | Chờ công bố |
| Pedestrian | 19 | Chờ công bố | Chờ công bố |
| Cyclist | 21 | Chờ công bố | Chờ công bố |
| **Tổng / F1 có trọng số** | **275** | Chờ công bố | Chờ công bố |

| Chỉ số hình học | Kết quả Coach | Điều kiện theo rubric |
| --- | --- | --- |
| Tổng số cặp ghép đúng lớp | Chờ công bố | BEV-IoU ≥ 0,50 |
| Số ca ngược đầu | Chờ công bố | Lệch hướng >90° |
| Sai số đáy trung bình | Chờ công bố | Mức tối đa khi ≤0,20 m và đạt ngưỡng kích thước |
| Sai số kích thước trung bình | Chờ công bố | Lấy độ lệch tương đối lớn nhất trong ba chiều ở từng cặp rồi tính trung bình. Ngưỡng ≤15%. |
| Số ca E7 theo BEV-IoU | Chờ công bố | BEV-IoU từ 0,50 đến dưới 0,70 trên các cặp đã ghép |

F1 có trọng số lấy số hộp Gold của từng lớp làm trọng số. [Rubric Gold](../RUBRIC.md#đối-chiếu-gold)

## Đối chiếu qua một cặp lượt

| Cặp lượt Coach dùng | Bắt thật (sai → đúng) | Gây thêm (đúng → sai) | Bỏ lọt (sai → sai) |
| --- | --- | --- | --- |
| Chờ công bố cặp T → K1 hoặc K1 → K2 và phạm vi chấm | Chờ công bố | Chờ công bố | Chờ công bố |

## Ba ca có số liệu để kiểm trên Gold

1. **Lỗi còn sót ở v1.** QC5 L2 xác minh **2 lỗi chính trong 15 hộp** đã kiểm. Tại `s05f16`, hộp `#644` có đáy cao khoảng **0,33 m** so với mặt đường ngay sát bánh. Hộp `#657` đang gán Bus, ảnh Cam03/Cam01 cho thấy cabin và thùng ben. Top có **853 điểm** trong hộp. Đối chiếu lại hai ca và ghi số lỗi còn sót trên phạm vi Coach chấm. [Nhật ký QC5](qc5.csv)
2. **Thao tác kiểm có thể gây thêm lỗi.** Xe ben `s05f16` ở L2 đổi từ Truck (`#3657` sau K1 vòng 1) sang Bus (sau K2 vòng 1). Cả **3 lượt vòng 2** giữ lớp Bus ở `#657`. Trước khi đổi lớp xe lớn, xem cả cabin và khoang hàng theo R-4N-05. Dùng cặp lượt và kết quả Coach để xác nhận số lần gây thêm trong phạm vi chấm. [Audit vòng 1](audit_log_r1.csv) · [Snapshot K2 vòng 2 L2](snapshots/r2_L2_K2.csv)
3. **Lỗi pre-label được giữ qua các lượt.** Hộp `s05f16 #416` ở pre-label L2 khớp tâm và kích thước với hộp `#644` ở bản v1. Đáy `z − h/2` giữ ở **−1,377 m** qua **6 snapshot T/K1/K2** của hai vòng. QC5 đo nền sát bánh khoảng **−1,71 m** và xác nhận E2. Dùng Gold để xác nhận ca giữ nguyên và ghi số sai đáy theo chuẩn của Coach. [Pre-label L2](snapshots/r0_L2.csv) · [Snapshot K2 vòng 2 L2](snapshots/r2_L2_K2.csv) · [Nhật ký QC5](qc5.csv)
