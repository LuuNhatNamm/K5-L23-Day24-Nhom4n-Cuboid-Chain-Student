# SCRIPT REPORT -- DAY 24

## Báo cáo kiểm chứng `checks.py` (vòng 1)

**Phạm vi:** `checks.py`, `script_eval_r1.json` và `flags_eval_r1.csv`
do người dùng cung cấp.

> **Quan trọng:** `R_HUONG` và `R_LOP` không phát sinh cờ trong 8
> snapshot vòng 1. Vì vậy, các ví dụ ở mục 4 là **ca kiểm thử tổng hợp
> (synthetic)** để xác nhận điều kiện trong code hoạt động đúng như dự
> kiến. Chúng không phải ví dụ lấy từ dữ liệu VF, không được tính vào
> precision/recall và không thay thế kiểm chứng trực quan bằng BEV/CVAT.

## 1. Sáu luật trong checks.py

  -----------------------------------------------------------------------
  Rule                    Mã lỗi                  Điều kiện trong code
  ----------------------- ----------------------- -----------------------
  `R_DAY` (`rule_day`)    E2                      Đáy hộp lệch ground ước
                                                  lượng hơn 0,3 m

  `R_SIZE` (`rule_size`)  E3                      Một trong ba kích thước
                                                  ngoài khoảng kích thước
                                                  class, có nới biên 15%

  `R_PTS` (`rule_pts`)    E6                      Ít hơn 5 điểm LiDAR
                                                  trong cuboid

  `R_CAR` (`rule_car`)    E6                      Car có `l < 4,1 m` và
                                                  đáy cao hơn ground trên
                                                  0,15 m

  `R_HUONG`               E1                      Car/Truck/Bus có
  (`rule_huong`)                                  `l < w`

  `R_LOP` (`rule_lop`)    E4                      Cyclist có `l > 3,8` và
                                                  `w > 1,7`, hoặc Car có
                                                  `l < 2,5`
  -----------------------------------------------------------------------

## 2. Kết quả script_eval vòng 1

JSON ghi nhận 8 snapshot đã chạy: `r1_L1_T`, `r1_L1_K1`, `r1_L2_T`,
`r1_L2_K1`, `r1_L3_T`, `r1_L3_K1`, `r1_L4_T`, `r1_L4_K1`.

  Chỉ số                                       Tử số   Mẫu số   Kết quả
  ------------------------------------------ ------- -------- ---------
  Precision tối thiểu theo đối chiếu audit        11      177     6,21%
  Recall theo đối chiếu audit                     11       39    28,21%

Có 29 dòng audit ngoài mẫu được JSON ghi nhận thuộc E5; các dòng này
không nằm trong mẫu số recall.

**Diễn giải:** 11/177 là precision tối thiểu theo phép đối chiếu audit
của script. Không thể kết luận 166 cờ còn lại đều là false positive. Cần
kiểm tra trực quan và đối chiếu audit trước khi phân loại cờ đúng/cờ
nhầm.

## 3. Kết quả theo rule

  Rule          Số cờ   Khớp audit   Precision tối thiểu
  ----------- ------- ------------ ---------------------
  `R_DAY`         101            3         3/101 = 2,97%
  `R_SIZE`         11            5         5/11 = 45,45%
  `R_CAR`          65            3          3/65 = 4,62%
  `R_PTS`           0            0                `null`
  `R_HUONG`         0            0                `null`
  `R_LOP`           0            0                `null`

`null` nghĩa là không có cờ để tính precision, không phải precision bằng
0%.

## 4. Ví dụ kiểm thử logic tổng hợp cho R_HUONG và R_LOP

### 4.1. R_HUONG -- E1

Điều kiện: class thuộc `Car`, `Truck`, `Bus` và `l < w` thì trả về
`["E1"]`.

  -----------------------------------------------------------------------
  Ca                Đầu vào           Kết quả mong đợi  Giải thích
  ----------------- ----------------- ----------------- -----------------
  H1 -- kích hoạt   Car, l=3,5 m,     `["E1"]`          `l < w`
                    w=1,8 m                             

  H2 -- không kích  Car, l=4,2 m,     `[]`              `l > w`
  hoạt              w=1,8 m                             

  H3 -- không áp    Pedestrian, l=0,6 `[]`              Không thuộc nhóm
  dụng class        m, w=0,5 m                          class được kiểm
                                                        tra
  -----------------------------------------------------------------------

**Giới hạn:** H1 chỉ chứng minh nhánh điều kiện `l < w` kích hoạt. Muốn
kết luận hộp bị xoay sai 90 độ trên dữ liệu thật, cần xác nhận quy ước
trục `l/w` của dataset và kiểm tra cuboid cùng point cloud/ảnh camera
bằng BEV hoặc CVAT.

### 4.2. R_LOP -- E4

Điều kiện: Cyclist có `l > 3,8` và `w > 1,7`, hoặc Car có `l < 2,5` thì
trả về `["E4"]`.

  -----------------------------------------------------------------------
  Ca                Đầu vào           Kết quả mong đợi  Giải thích
  ----------------- ----------------- ----------------- -----------------
  L1 -- Cyclist     Cyclist, l=4,2 m, `["E4"]`          Thỏa cả hai
  kích hoạt         w=2,0 m                             ngưỡng Cyclist

  L2 -- Car kích    Car, l=2,3 m,     `["E4"]`          `l < 2,5`
  hoạt              w=1,6 m                             

  L3 -- không kích  Cyclist, l=1,8 m, `[]`              Không thỏa ngưỡng
  hoạt              w=0,8 m                             

  L4 -- không kích  Car, l=4,2 m,     `[]`              `l` không nhỏ hơn
  hoạt              w=1,8 m                             2,5
  -----------------------------------------------------------------------

**Giới hạn:** Đây là heuristic theo code, không phải bằng chứng độc lập
rằng class bị gán sai. Cần kiểm tra nhãn thật, kích thước hộp và ngữ
cảnh point cloud/camera trước khi xác nhận E4.

## 5. Chạy kiểm thử tái lập

Đặt `verify_rule_examples.py` cùng thư mục với `checks.py`, sau đó chạy:

``` bash
python verify_rule_examples.py
```

Script gọi trực tiếp `rule_huong` và `rule_lop`, so sánh kết quả với
expected output và in `PASS`/`FAIL`. Các ca tổng hợp không được đưa vào
`script_eval.py` và không làm thay đổi precision/recall vòng 1.

## 6. Kết luận và việc còn thiếu

1.  `checks.py` có đủ 6 hàm rule.
2.  `R_HUONG` và `R_LOP` không phát sinh cờ trong 8 snapshot vòng 1;
    chưa có ca thực nghiệm dương tính để tính precision/recall riêng.
3.  H1--H3 và L1--L4 là kiểm thử logic tổng hợp, không phải ca VF đã
    kiểm chứng.
4.  Muốn có ví dụ kiểm chứng trên dữ liệu thật, cần có frame/box ID
    thực, chạy rule trên snapshot, mở đúng cuboid bằng BEV/CVAT và ghi
    lại kết luận.
5.  Không đưa ví dụ tổng hợp vào TP/FP/FN hoặc số liệu precision/recall.
6.  Số cờ vòng 2 chưa có trong dữ liệu hiện tại; cần cập nhật sau khi
    chạy QC vòng 2.

## 7. Tệp bàn giao

-   `checks.py` -- mã nguồn 6 rules.
-   `script_report.md` -- báo cáo mô tả luật, kết quả vòng 1 và ví dụ
    kiểm thử.
-   `verify_rule_examples.py` -- script kiểm thử tái lập cho `R_HUONG`
    và `R_LOP`.
-   `script_eval_r1.json`, `flags_eval_r1.csv` -- kết quả vòng 1.
