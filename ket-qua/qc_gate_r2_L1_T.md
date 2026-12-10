# Cổng QC vòng 2 · L1 · Lượt tác giả Nam

Đầu vào là `r1_L1_K2.csv` tại commit `ba23d91`, gồm 69 cuboid. Bản bàn giao xuất từ CVAT local task 5, job 5, gồm 68 cuboid trên đúng 6 frame. Mình rà Top và camera ở cả hai dải ≤30 m và >30 đến 50 m. Các ID trong bảng là ID của snapshot dùng để chuyền, kể cả khi CVAT local cấp lại ID. [Lịch vòng 2](schedule_r2.csv) · [Snapshot bàn giao](snapshots/r2_L1_T.csv)

## Thay đổi sau khi rà

| Frame và ID | Mã | Thao tác và bằng chứng |
| --- | --- | --- |
| `s01f13 #3730` | E5 | Thêm Pedestrian khoảng 9,5 m. Cam08 thấy người đứng ở trạm xe buýt. Điểm LiDAR chiếu lên thân người tách khỏi mặt phẳng bảng quảng cáo phía sau. |
| `s01f32 #3687` | E6 | Xóa hộp Car. Cam05 và cam09 cho thấy vùng hộp là khoảng trống mặt đường cạnh xe xanh. 24 điểm nằm sát mặt đường, thiếu cụm thân xe trong Top và Side. |
| `s03f55 #3727` | E6 | Xóa hộp Pedestrian. Cam05 và cam06 chiếu hộp vào bụi cây. Mặt cắt 21 điểm không cho thấy cụm người tách khỏi hàng cây. Bản K1 vòng 1 đã bật rồi bản K2 tắt `occluded` cho hộp này. |
| `s01f05 #3669` | E2 | Hạ đáy từ −1,30 m xuống −1,64 m và giữ mép trên. Các điểm mặt đường hai đầu hộp nằm quanh −1,66 m. Cam09 xác nhận xe trên làn đường. |
| `s02f15 #3692, #3696` | E8 | Bật `occluded` cho cả hai Car. Cam05 và cam06 thấy lan can che mép dưới và vùng bánh xe. |
| `s02f15 #3705` | E8 | Bật `occluded` cho Pedestrian. Cam08 thấy xe máy dựng phía trước che phần chân người. |

## Cờ còn lại trước khi chuyền Thủy

Script phát 19 cờ trên đầu vào và 15 cờ trên bản bàn giao. Bốn cờ hết sau khi chỉnh `3669` và xóa `3687`, `3727`. Các cờ còn lại có lý do giữ hộp hoặc cần K1 phân xử.

| Frame và ID | Cờ | Lý do |
| --- | --- | --- |
| `s01f05 #3666` | E2 | Cam06 thấy xe van phía bên kia dải phân cách. Dải điểm sát hộp quanh −2,18 m, chênh đáy khoảng 0,25 m. |
| `s01f05 #3670` | E3 | Cam01 và cam03 cho thấy van cao, hai mép bị cây che một phần. Với 74 điểm trong hộp, chưa đủ căn cứ xác định chiều cao hoặc phân loại lại van. |
| `s01f05 #3671` | E2 | Cam01 thấy người sau bụi cây. Vị trí chân bị che, sai khác mặt đất ước lượng cần xác minh. |
| `s01f13 #3679` | E2 | Cam09 thấy thân xe bị dải cây che phần thấp. Mặt nền của làn xe sau dải cây chưa tách được chắc chắn. |
| `s02f15 #3691` | E6 | Cam09 thấy xe thật bị che một phần bởi xe phía trước. Dải điểm đứng trên thân xe vẫn hiện rõ trong cụm 207 điểm. |
| `s02f15 #3692` | E2 | Cam05 thấy xe sau lan can. Nền gần hộp ở khoảng −1,82 m, chênh đáy khoảng 0,27 m. |
| `s02f15 #3696` | E2 | Cam06 thấy xe sau lan can. Nền gần hộp khoảng −1,78 đến −1,82 m, chênh đáy khoảng 0,17–0,21 m. |
| `s02f15 #3698` | E2, E6 | Cam09 cho thấy xe thật bị che một phần. Có 72 điểm trong hộp. Mặt đỡ ở sát dải phân cách còn ít điểm, giữ đáy để K1 kiểm bên hông. |
| `s02f15 #3699` | E6 | Cam01 thấy xe phía trước che hình chiếu. Cụm xa có 30 điểm, cần tách vật phía sau theo chiều sâu trước khi quyết định. |
| `s02f15 #3705` | E2 | Cam08 cho thấy người đứng sau xe máy dựng. Mặt nền vỉa hè và mặt đường khác cao độ, chân bị che. Đã xử lý thuộc tính che khuất. |
| `s02f15 #3706` | E3 | Cam09 và BEV thấy một cụm riêng trước van ở gần 40 m. Hộp có 27 điểm và thiếu hai đầu xe, chưa đủ căn cứ nới chiều dài từ 1,345 m chỉ để hết cờ. |
| `s02f41 #3709` | E6 | Cam03 thấy rõ phần đuôi xe thật, hộp có 74 điểm. Luật phát cờ khi xe ngắn và đáy cao theo ước lượng. |
| `s03f55 #3720` | E2 | Cam09 thấy phần xe sau bụi, còn mặt đỡ bị khuất. Ước lượng nền của script chịu ảnh hưởng bởi vùng dải cây. |
| `s03f55 #3721` | E6 | Cam01 có xe trắng trùng một phần hình chiếu, hộp có 71 điểm. Cần tách lớp sâu với xe phía trước trước khi kết luận hộp ma. |

Thủy nhận lượt K1 và ghi phát hiện vào `audit_log_r2.csv` với `luot=2`. Các thay đổi của lượt tác giả được lưu ở bảng trên để giữ đúng hai lượt kiểm trong công cụ đối chiếu audit. Ảnh và dữ liệu LiDAR phục vụ rà hộp lưu local.
