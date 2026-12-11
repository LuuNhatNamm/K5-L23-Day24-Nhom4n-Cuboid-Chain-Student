# Báo cáo thay đổi v1 · Nhóm 4n, Lab Day 24

Nhóm giữ nguyên công thức, vai tác giả và phần việc đã chốt trong báo cáo v0. Vòng 2 có 12 snapshot trên cùng 24 frame, với 42 dòng audit đã đối chiếu. Năm dòng từ Thủy và Đức xác nhận có thay đổi, nguồn lỗi còn chờ đối chiếu. [Báo cáo v0](member_report_v0.md) · [Audit vòng 2](audit_log_r2.csv) · [Đối chiếu bàn giao](session.md#hồ-sơ-bàn-giao-và-audit-vòng-2)

| Thành viên | Chỉ số theo v0 | Vòng 1 | Mục tiêu vòng 2 | Kết quả vòng 2 |
| --- | --- | ---: | ---: | --- |
| Lưu Nhật Nam · L1 | Dòng E3 nguồn T qua K1/K2 trên 10 hộp T | 1/71 × 10 ≈ 0,14 | 0 | Chưa đủ dữ liệu. Bản T có 68 hộp. K1 ghi E3 trên Cyclist `3706` với nguồn chưa rõ. K2 bổ sung 1 dòng E6. |
| Lê Hoàng Đức · L2 | Dòng E3 nguồn T ở K1 trên 10 hộp T | 2/65 × 10 ≈ 0,31 | ≤0,15 | Chưa đủ dữ liệu. Bản T có 65 hộp. Cần audit K1 đúng snapshot vòng 2 từ Quang. |
| Trần Hữu Thủy · L3 | Ca E5 nguồn T đã xử lý qua K1/K2 trên mỗi frame | 9/6 = 1,50 | ≤1,00 | **11/6 ≈ 1,83, chưa đạt.** Riêng K1 đã khôi phục 11 hộp vắng ở bản T trên 6 frame. K2 giữ các hộp này trong snapshot bàn giao. |
| Nguyễn Mạnh Quang · L4 | Ca E4 nguồn T được xử lý ở K1 trên 10 hộp T | 3/65 × 10 ≈ 0,46 | ≤0,20 | Chưa đủ dữ liệu. Bản T có 65 hộp. K2 có 3 dòng E4 nguồn T đã xử lý. Chỉ số đã chốt cần số liệu từ K1 của Đức. |

Theo rubric, ca thiếu số liệu so sánh hoặc xấu đi được tính 0 ở mục cải thiện nếu nộp tại trạng thái hiện tại. Nhóm đo lại ba dòng còn thiếu sau khi nhận audit K1/K2 đúng vòng và đối chiếu nguồn lỗi. [Cách chấm](../RUBRIC.md#cách-tính-7-điểm-cải-thiện)

## Bằng chứng áp dụng guideline v1

- **ĐX-01 · E5.** K1 L3 bổ sung 11 hộp cần gán sau khi quét theo khoảng cách. Báo cáo audit ghi camera, cụm điểm, khoảng cách và ID mới cho từng hộp. K2 L4 khôi phục thêm 3 hộp vắng trong bản K1.
- **ĐX-02 · E6.** K1 L3 bỏ 4 hộp ma sau khi đối chiếu hình chiếu và LiDAR. K2 L2 giữ hộp `635` ở khoảng 36,4 m vì ảnh chưa đủ căn cứ xác nhận hộp ma. Ca này được đưa vào QC5.
- **ĐX-03 · E8.** K2 L4 bật `occluded` cho 10 hộp, với căn cứ ghi trong audit. L2 `s01f50` còn một thay đổi `occluded` ở hộp `634` cần xác nhận.
- **ĐX-04 · E3.** K1 L3 chỉnh kích thước hai hộp Truck. K1 L1 chỉnh chiều dài Cyclist `3706` từ 1,34 m xuống 1,27 m và giữ số đo dù cờ E3 còn. Mẫu QC5 dựa trên bản K2 đã bàn giao và ghi lỗi sau khi xác minh.

[Guideline v1](guideline_v1.md) · [Phiếu đề xuất](cr_form.csv) · [Cổng QC của Nam](qc_gate_r2_Nam.md) · [Kế hoạch QC5](decision.md)
