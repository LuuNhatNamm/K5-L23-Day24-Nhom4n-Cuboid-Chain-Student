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

- Snapshot T lấy từ nhánh `thuy` tại `72f13f8` (129 hộp). Snapshot K1 lấy từ nhánh `quang` tại `cc8df15` (162 hộp). Hai tệp gốc lưu trong `snapshots/`.
- K1 trùng pre-label r0 ngoài hai lượt đổi lớp. So với T, K1 đưa 37 ID r0 trở lại và làm mất 4 ID T đã thêm. K2 bắt đầu từ đúng snapshot K1, kiểm lại theo ảnh và LiDAR, xóa 29 trong 37 hộp được đưa trở lại và khôi phục 4 hộp T bị mất.
- Nhật ký K1 trên nhánh `quang` mô tả lượt kiểm trên r0. Nhật ký vòng 1 trong nhánh này có các dòng K2 do Nam ghi từ snapshot K1 thực tế. Các dòng `da_sua=khong` cần phân xử.
