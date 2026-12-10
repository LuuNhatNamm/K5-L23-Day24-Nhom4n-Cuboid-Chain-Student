# Báo cáo điểm yếu v0 · Nhóm 4n, Lab Day 24

Nhóm rà 24 frame của L1–L4 dựa trên 68 dòng audit vòng 1. Nhật ký ghi 47 dòng đã xử lý tại lượt ghi và 21 dòng `da_sua=khong` tại lượt ghi. K2 ghi 35 dòng, trong đó 20 đã xử lý và 15 còn mở tại lượt K2. Hai dòng còn mở ở K1 L2 đã có kết quả xử lý tương ứng ở K2. [Audit vòng 1](audit_log_r1.csv) · [Lịch chuyền](schedule.csv)

## Bảng 1 · Mã lỗi theo tác giả

Bảng lấy các dòng có `nguon_loi=T` theo cách đếm của `audit_report.py`. Các số gồm cả ca đã xử lý và ca đang chờ xác nhận. Một vật có thể xuất hiện ở hai lượt với hai ID CVAT, như ca E3 tại `s05f16` từ ID 456 trong T sang ID 3658 trong K1.

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nam (L1) | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Đức (L2) | 0 | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 4 |
| Thủy (L3) | 1 | 0 | 2 | 0 | 19 | 0 | 0 | 0 | 22 |
| Quang (L4) | 0 | 1 | 1 | 3 | 2 | 0 | 0 | 0 | 7 |
| **Tổng** | **1** | **1** | **7** | **4** | **21** | **0** | **0** | **0** | **34** |

## Bảng 2 · Lỗi K2 ghi nhận theo người kiểm K1

Các cột E1–E8 đếm dòng K2 có nguồn `T` hoặc `PL` theo lịch K1. Cột cuối đếm riêng nguồn `K1`. Ca E3 trên hộp Cyclist `529` tại `s02f15` được ghi là nguồn K1 và đang chờ kiểm lại.

| Người kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm theo audit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nam (L4) | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 0 |
| Đức (L1) | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| Thủy (L2) | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 0 |
| Quang (L3) | 1 | 0 | 2 | 1 | 20 | 4 | 1 | 0 | 29 | 0 |
| **Tổng** | **1** | **0** | **4** | **2** | **22** | **4** | **1** | **0** | **34** | **1** |

Trong 20 dòng E5 phát hiện ở K2 L3, 10 hộp đã được bổ sung và 10 ứng viên còn chờ phân xử. Chín thay đổi `occluded` từ K1 sang K2 của L4 đang chờ xác nhận riêng theo đối chiếu snapshot. [Ghi chú bàn giao](session.md)

## Mỗi người một điểm yếu và một hành động

Các mục tiêu dưới đây là đề xuất để từng thành viên xác nhận trước vòng 2. Khi đo lại, giữ cùng phần việc, vai tác giả, điều kiện lọc audit và đơn vị. Các chỉ số trên 10 hộp dùng số hộp thực tế của snapshot T trong từng vòng.

| Thành viên | Điểm yếu ghi nhận ở vòng 1 | Hành động ở vòng 2 | Chỉ số vòng 1 → mục tiêu vòng 2 |
| --- | --- | --- | --- |
| **Lưu Nhật Nam** | L1 có 1 dòng E3 nguồn T qua K1/K2. Hộp Car `467` ở `s01f05` cao 2,516 m, vượt ngưỡng cờ 2,415 m và đang chờ xác minh. | Đối chiếu Side và ảnh với 100% hộp Car bị cờ E3 trước khi xuất bản T L1. | Dòng E3 nguồn T của L1 qua K1/K2 trên 10 hộp T. Vòng 1 **(1/71) × 10 ≈ 0,14**. Mục tiêu **0**. |
| **Lê Hoàng Đức** | K1 L2 ghi 2 cờ E3 nguồn T, đều liên quan chiều rộng Truck tại `s05f16`. K2 xác nhận một hộp cần chỉnh rộng và đổi hộp kia sang Bus. | Kiểm chiều rộng và dấu hiệu cabin hoặc khoang xe của 100% hộp Truck bị cờ E3 trước khi xuất bản T L2. | Dòng E3 nguồn T ở lượt K1 của L2 trên 10 hộp T. Vòng 1 **(2/65) × 10 ≈ 0,31**. Mục tiêu **≤0,15**. |
| **Trần Hữu Thủy** | L3 có 9 ca E5 nguồn T đã xử lý qua K1/K2. Xe SUV ở `s03f16` là một ví dụ hộp có trong r0 rồi vắng trong T. | Soát vật thiếu trên đủ **6/6 frame** L3 bằng Top và camera trước khi xuất bản T. | Ca E5 nguồn T đã xử lý qua K1/K2 trên mỗi frame L3. Vòng 1 **9/6 = 1,50**. Mục tiêu **≤1,00**. |
| **Nguyễn Mạnh Quang** | K1 L4 sửa 3 ca E4 nguồn T, đều là hộp Car cần đổi sang Truck. | Kiểm ảnh cabin, cửa kính và khoang hàng của mọi van hoặc xe có thùng trước khi xuất bản T L4. | Ca E4 nguồn T đã xử lý ở lượt K1 của L4 trên 10 hộp T. Vòng 1 **(3/65) × 10 ≈ 0,46**. Mục tiêu **≤0,20**. |

## Lỗi lặp lại và đề xuất đổi quy tắc

| Mã lỗi | Số dòng vòng 1 | Rule ID | Đề xuất chờ duyệt |
| --- | ---: | --- | --- |
| E5 · Thiếu hộp | 29, gồm 16 đã xử lý và 13 còn mở tại lượt ghi | R-4N-07 | **ĐX-01** · Quét theo dải khoảng cách và ghi camera cùng mốc LiDAR cho vật thiếu. |
| E6 · Hộp ma | 11, đều đã xử lý tại lượt ghi | R-4N-02 | **ĐX-02** · Kiểm tra ảnh chiếu và cụm điểm trước khi xóa, nhất là ở cây, lan can và nền đường. |
| E8 · Che khuất | 10, đều đã xử lý tại lượt ghi | R-4N-01 | **ĐX-03** · Ghi vật che khi đổi `occluded` và đối chiếu lại thuộc tính sau chuyển task. |
| E3 · Sai kích thước | 8, gồm 3 đã xử lý và 5 còn mở tại lượt ghi | R-4N-06 | **ĐX-04** · Ghi chiều bị cờ và số đo hai mép theo ảnh và LiDAR trước khi chỉnh. |

[Phiếu đề xuất](cr_form.csv) · [Guideline v0](guideline_v0.md) · [Cách tính cải thiện](../RUBRIC.md#cách-tính-7-điểm-cải-thiện)
