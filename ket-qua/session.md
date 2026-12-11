# Phiên Lab 24 · Nhóm 4n

- **Mã nhóm** Nhom4n. **Lớp** L23.
- **Thứ tự thành viên** Nam, Đức, Thủy, Quang.
- **Nguồn frame** Data-VF gồm 300 frame LiDAR trong 5 sequence.
- **Cách lấy mẫu** Coach hướng dẫn nhóm tự bốc ngẫu nhiên. Nhóm lấy 24 frame duy nhất, giữ thứ tự bốc và chia 6 frame liên tiếp cho mỗi phần việc.
- **Seed do nhóm dùng** `3895380092`.
- **SHA256 danh sách frame** `121792a50860d26aa627f2253add9f048059042054036d01248f9183f81b37d5`.
- **Cách tái lập** Liệt kê sequence theo số tăng dần. Trong mỗi sequence, sắp timestamp LiDAR tăng dần rồi đánh chỉ số từ 0. Từ danh sách mã đó, chạy `random.Random(seed).sample(pool, 24)` bằng Python 3.13 và giữ nguyên thứ tự kết quả.

## Vai phụ trách

| Thành viên | Trách nhiệm |
| --- | --- |
| Nam | Nhóm trưởng, chốt guideline v0/v1, tổng hợp audit và snapshot, viết báo cáo nhóm |
| Đức | Công cụ CVAT, PointPillars và script QC |
| Thủy | Rà ca khó, mã lỗi và chuẩn bị đề xuất quy tắc |
| Quang | Điều phối mẫu QC5 và quét frame |

## Lịch vòng 1

| Phần | Frame | Tác giả | K1 | K2 | Task ID |
| --- | --- | --- | --- | --- | --- |
| L1 | s03f55, s01f32, s01f13, s02f15, s01f05, s02f41 | Nam | Đức | Thủy | 1 (job 1) |
| L2 | s05f16, s01f50, s01f49, s02f59, s01f30, s05f55 | Đức | Thủy | Quang | Chờ tạo |
| L3 | s04f33, s01f19, s03f16, s01f28, s02f37, s01f03 | Thủy | Quang | Nam | Bản kiểm K2 trên CVAT máy Nam (task 4, job 4) |
| L4 | s04f10, s05f19, s05f14, s02f39, s03f08, s03f32 | Quang | Nam | Đức | Chờ tạo |

## Pre-label L1

- Chạy PointPillars với cấu hình mặc định của Day 14 khi nhóm chưa chốt cấu hình chung.
- Task CVAT 3D gồm 6 frame đúng lịch, mỗi frame có 7 ảnh camera. Đã nạp 199 cuboid và xuất `snapshots/r0_L1.csv` ngay sau khi nạp.
- Số hộp theo frame theo thứ tự bốc gồm s03f55 (38), s01f32 (42), s01f13 (27), s02f15 (30), s01f05 (30), s02f41 (32).

## Đối chiếu bàn giao L3 vòng 1

- Bản r0 và T lấy từ nhánh `thuy` tại `c2559c5`. Bản r0 có 162 hộp, đã sửa tên cột `iêframe` thành `frame`. Bản T có 69 hộp.
- Bản K1 có 70 hộp, lấy từ commit `7b65f9f` trên nhánh `quang` và xác nhận lại tại `9de4d15`. K1 giữ bản T và khôi phục xe `3559` ở `s03f16`.
- Nam kiểm K2 trên bản K1 70 hộp bằng LiDAR và ảnh chiếu. K2 bổ sung 10 hộp, xóa 4 hộp ma và căn lại 2 hộp Truck. Bản xuất từ CVAT local task 4, job 4 có 76 hộp trên đúng 6 frame. Giữ ID bàn giao cho các hộp có sẵn và cấp ID riêng cho hộp mới.
- Audit L3 gồm 1 dòng K1 của Quang và 29 dòng K2 của Nam. Trong K2 có 16 dòng đã xử lý và 13 dòng cần phân xử. Lịch sử bản T, K1 và K2 trước khi đối chiếu lại nằm ở commit `b2e5bc4` trên nhánh `LuuNam`.

## Hồ sơ vòng 1 để nhóm rà lại

Mỗi phần có đủ 4 snapshot, mỗi snapshot có đúng 6 frame theo lịch. Các số dưới đây là số cuboid trong từng snapshot.

| Phần | r0 | T | K1 | K2 | Dòng audit K1 | Dòng audit K2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | 199 | 71 | 69 | 69 | 5 | 2 |
| L2 | 108 | 65 | 65 | 65 | 2 | 2 |
| L3 | 162 | 69 | 70 | 76 | 1 | 29 |
| L4 | 84 | 65 | 63 | 65 | 25 | 2 |

- Nguồn snapshot và audit gồm `LuuNam@7705308`, `duc@0c39da5`, `quang@9de4d15` và `thuy@c2559c5`. Bản L1 K2 lấy từ Thủy theo lịch. Bản r0 L4 lấy tệp `r0_L4.csv`.
- `audit_log_r1.csv` có 68 dòng, gồm 47 dòng đã xử lý ở lượt ghi và 21 dòng có `da_sua=khong` ở lượt ghi. Hai ca L2 được Thủy ghi còn mở ở K1 đã có dòng xử lý tương ứng của Quang ở K2. Khi gộp, chuẩn hóa tên theo lịch, giữ một dòng K1 L3 đã có trong audit Nam và dùng lớp trước kiểm `Truck` cho hộp 3657 ở L2. Ghi chú giữ nguyên việc Quang đã đổi hộp thành `Bus`.
- Tệp mới của Đức tại `duc@aa0f2ec` có 5 dòng K1 L1, 2 dòng về L4 và 68 dòng gán tác giả L2. Đã gộp 5 dòng K1 L1 sau khi đối chiếu số thứ tự dòng với ID trong bản T và các thay đổi trong K1. Chuẩn hóa `02f15` thành `s02f15`, `s03f56` thành `s03f55` theo snapshot. Ca E5 để trống ID trước kiểm và ghi ID mới 529 trong ghi chú.
- Đức xác nhận ca `s03f08` là `Car` và mục 65 tại `s05f19` là hộp gán thêm. Đã gộp cả hai vào L4 K2 dưới mã E5 mức nặng, với ID sau kiểm lần lượt là `594` và `595`. Ca `s05f19` khớp vị trí hộp r0 ID `71` bị bỏ khỏi T. Chín hộp L4 K2 quay về giá trị `occluded` của T vẫn cần xác nhận riêng.
- Thủy cần xác nhận nhật ký thay đổi `occluded` ở L1 K2. Đối chiếu hai snapshot cho thấy hộp `526` trong K1 thành `3727` trong K2 ở `s03f55`, với `occluded` đổi từ 1 thành 0.

## Vòng 2

- Theo xác nhận của Nam ngày 11/12/2026, Coach đã duyệt ĐX-01, ĐX-02, ĐX-03 và ĐX-04. Nhóm áp dụng các thay đổi trong `guideline_v1.md` và ghi trạng thái trong `cr_form.csv`.
- `schedule_r2.csv` giữ nguyên tác giả, 24 frame và thứ tự của vòng 1. Hai vai K1/K2 được đổi chỗ. Snapshot mở đầu của mỗi lượt T là bản K2 vòng 1 của phần tương ứng.
- Nam đã xuất bản T vòng 2 của L1 từ task 5, job 5 trên CVAT local. Snapshot có 68 hộp trên 6 frame. Kết quả kiểm và lý do của 15 cờ còn lại nằm trong `qc_gate_r2_L1_T.md`. Lượt kế tiếp của L1 là K1 của Thủy.
- Nam đã kiểm K1 của L3 từ bản T của Thủy tại `e44f9bf`. Bản K1 xuất từ CVAT local task 6, job 6 có 77 hộp và 17 dòng audit. Lượt kế tiếp của L3 là K2 của Quang.
- Nam đã kiểm K2 của L4 từ bản K1 của Đức tại `061c3ff`. Bản K2 xuất từ CVAT local task 7, job 7 có 66 hộp và 20 dòng audit. Cổng QC ghi lại khác biệt nguồn bàn giao vòng 1 và lý do giữ các cờ còn lại. [Cổng QC hai lượt của Nam](qc_gate_r2_Nam.md)
