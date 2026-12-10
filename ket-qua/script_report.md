# Kiểm chứng script vòng 1 · Day 24 · Nhóm 4n

Nhóm chạy 6 luật trên 8 snapshot, gồm bản T và K1 của L1–L4. Kết quả cho **recall 28,21% (11/39)** và **precision tối thiểu 6,21% (11/177)**. Có 29 dòng E5 ngoài mẫu số vì phép đo ghép cờ với ID hộp đã tồn tại. Trong 166 cờ chưa khớp audit, báo cáo xác nhận hai cờ nhầm sau khi đối chiếu trực quan. [Kết quả JSON](script_eval_r1.json) · [Danh sách cờ](flags_eval_r1.csv) · [Audit vòng 1](audit_log_r1.csv)

## Kết quả theo mã lỗi

| Mã lỗi | Dòng audit đối chiếu được | Cờ | Khớp audit | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 | 1 | 0 | 0 | 0/1 = 0% | `null` |
| E2 | 3 | 101 | 3 | 3/3 = 100% | 3/101 = 2,97% |
| E3 | 8 | 11 | 5 | 5/8 = 62,50% | 5/11 = 45,45% |
| E4 | 5 | 0 | 0 | 0/5 = 0% | `null` |
| E5 | 0 | 0 | 0 | `null` | `null` |
| E6 | 11 | 65 | 3 | 3/11 = 27,27% | 3/65 = 4,62% |
| E7 | 1 | 0 | 0 | 0/1 = 0% | `null` |
| E8 | 10 | 0 | 0 | 0/10 = 0% | `null` |
| **Tổng** | **39** | **177** | **11** | **11/39 = 28,21%** | **11/177 = 6,21%** |

`null` là trường hợp mẫu số bằng 0. Precision là cận dưới theo audit vì ngoài các cờ đã khớp, vẫn có thể có lỗi chưa được ghi.

## Kết quả theo luật

| Luật | Mã lỗi | Điều kiện phát cờ | Cờ | Khớp audit | Precision tối thiểu |
| --- | --- | --- | ---: | ---: | ---: |
| `R_DAY` | E2 | Đáy hộp lệch mặt đất ước lượng hơn 0,30 m | 101 | 3 | 3/101 = 2,97% |
| `R_SIZE` | E3 | Một chiều kích thước vượt dải của lớp sau khi nới biên 15% | 11 | 5 | 5/11 = 45,45% |
| `R_PTS` | E6 | Có dưới 5 điểm LiDAR trong hộp | 0 | 0 | `null` |
| `R_CAR` | E6 | Car dài dưới 4,1 m và đáy cao hơn mặt đất ước lượng trên 0,15 m | 65 | 3 | 3/65 = 4,62% |
| `R_HUONG` | E1 | Car, Truck hoặc Bus có chiều dài nhỏ hơn chiều rộng | 0 | 0 | `null` |
| `R_LOP` | E4 | Cyclist dài trên 3,8 m và rộng trên 1,7 m, hoặc Car dài dưới 2,5 m | 0 | 0 | `null` |

`R_SIZE` có 5 cờ khớp, nhiều nhất trong 6 luật. So với 3 luật mẫu chạy trên cùng bộ audit, `R_CAR` bổ sung 3 ca khớp, nâng recall từ 8/39 lên 11/39. `R_HUONG` và `R_LOP` có kết quả kiểm thử điều kiện ở bên dưới. [Mã nguồn](checks.py)

## Ví dụ đã kiểm trên dữ liệu VF

| Kết luận | Snapshot trước lượt kiểm | Frame và ID | Luật | Bằng chứng |
| --- | --- | --- | --- | --- |
| Cờ đúng | `r1_L3_K1.csv` | `s02f37 #3521` | `R_CAR` / E6 | Cam01 và cam07 chiếu hộp lên bồn cỏ và bụi cạnh tượng. Audit K2 ghi xóa hộp. |
| Cờ đúng | `r1_L3_K1.csv` | `s02f37 #3526` | `R_CAR` / E6 | Tâm cách LiDAR 0,40 m. Cam01 và cam09 chiếu hộp vào vùng nắp ca-pô xe gắn cảm biến. Audit K2 ghi xóa hộp. |
| Cờ đúng | `r1_L4_T.csv` | `s03f32 #117` | `R_CAR` / E6 | Cam07 và cam08 cho thấy bụi cây trong hộp. Xe phía sau nằm ngoài cụm điểm của hộp. Audit K1 ghi xóa hộp. |
| Cờ nhầm | `r1_L3_K1.csv` | `s02f37 #3530` | `R_DAY` / E2 | Script lấy nền khoảng −1,76 m và tính chênh đáy 0,31 m. Mặt cắt LiDAR cạnh chân nằm khoảng −1,47 đến −1,50 m, cách đáy hộp khoảng 0,02–0,05 m. Cam07 và cam08 xác nhận người đứng trên vỉa hè. |
| Cờ nhầm | `r1_L3_K1.csv` | `s03f16 #3546` | `R_CAR` / E6 | Cam01 và cam03 xác nhận xe trước ngã tư. BEV và mặt cắt cho thấy cụm điểm nằm trong vùng thân xe, với 272 điểm trong hộp. |

## Ca tổng hợp cho hai luật chưa phát cờ

| Ca | Luật | Lớp | Dài (m) | Rộng (m) | Kết quả mong đợi |
| --- | --- | --- | ---: | ---: | --- |
| H1 | `R_HUONG` | Car | 1,8 | 3,5 | `["E1"]` |
| H2 | `R_HUONG` | Car | 4,2 | 1,8 | `[]` |
| H3 | `R_HUONG` | Pedestrian | 0,6 | 0,5 | `[]` |
| L1 | `R_LOP` | Cyclist | 4,2 | 2,0 | `["E4"]` |
| L2 | `R_LOP` | Car | 2,3 | 1,6 | `["E4"]` |
| L3 | `R_LOP` | Cyclist | 1,8 | 0,8 | `[]` |
| L4 | `R_LOP` | Car | 4,2 | 1,8 | `[]` |

Bảy ca tổng hợp kiểm điều kiện của code và nằm ngoài phép đo vòng 1. `R_HUONG` chỉ đọc tỷ lệ hai cạnh để phát cờ. Khi xác nhận E1, cần đối chiếu yaw với trục điểm hoặc hướng đầu xe trên camera. `R_LOP` dùng kích thước để chọn hộp cần xác minh lớp. [File kiểm thử](verify_rule_examples.py)

## Chạy lại

Chạy tại thư mục gốc của repo và thay `DUONG_DAN_DATA_VF` bằng đường dẫn dữ liệu local.

```powershell
python ket-qua/verify_rule_examples.py
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --out ket-qua/script_eval_r1.json --flags-out ket-qua/flags_eval_r1.csv
```

Khi chuyền vòng 2, dùng cờ để chọn hộp cần xem lại. Ghi số cờ, cách xử lý và lý do giữ các hộp còn cờ. Quét cả frame để tìm vật thiếu theo guideline.
