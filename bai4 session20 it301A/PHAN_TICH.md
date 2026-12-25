# PHÂN TÍCH – VIETTEL POST MANIFEST CLI

## 1. Dữ liệu và mục tiêu

Mỗi bưu phẩm có dạng `(giờ nhận, mã)`. Mỗi bưu cục tự quản lý danh sách đã tăng dần theo giờ nhận. Trung tâm trộn lần lượt các danh sách để tạo bảng kê chung, không sắp xếp lại toàn bộ dữ liệu.

Dữ liệu mẫu có ba bưu cục:

| Bưu cục | Giờ nhận – mã |
|---|---|
| Cầu Giấy | 07:10–VP1001, 08:20–VP1003, 10:00–VP1005 |
| Hà Đông | 07:10–VP1002, 09:00–VP1004 |
| Long Biên | 08:00–VP1006, 10:30–VP1007, 11:30–VP1008 |

## 2. Input/Output từng chức năng

### Chức năng 1 – Xem các bưu cục
- Input: chọn 1.
- Xử lý: duyệt từng bưu cục, đếm số phần tử.
- Output: số thứ tự, tên và số bưu phẩm của từng bưu cục.
- Bưu cục rỗng vẫn được hiển thị với số lượng 0.

### Chức năng 2 – Nhận bưu phẩm
- Input: số bưu cục, mã bưu phẩm, giờ nhận.
- Kiểm tra theo thứ tự bắt buộc:
  1. Số bưu cục từ 1 đến k.
  2. Mã có dạng VP và 4 chữ số.
  3. Mã chưa tồn tại ở mọi bưu cục, so sánh không phân biệt hoa thường.
  4. Giờ đúng HH:MM, trong khoảng 06:00–21:00.
  5. Giờ mới không sớm hơn giờ cuối của bưu cục được chọn.
- Output thành công: `Đã nhận <mã> tại bưu cục <tên>`.
- Output lỗi: `Lỗi: <nội dung lỗi>` đúng thứ tự trên.
- Dữ liệu sai không được thêm vào danh sách.

### Chức năng 3 – Xem bảng kê chung
- Input: chọn 3.
- Xử lý: gọi `merge_all`, trộn lần lượt từng bưu cục.
- Output: bảng kê tăng dần theo giờ và dòng `Tổng <n> bưu phẩm, <c> phép so sánh`.
- Không sửa danh sách gốc của các bưu cục.

### Chức năng 4 – Xem bưu phẩm trong khung giờ
- Input: giờ bắt đầu và giờ kết thúc.
- Xử lý: kiểm tra định dạng, kiểm tra giờ bắt đầu không muộn hơn giờ kết thúc; lọc cả hai đầu.
- Output: các bưu phẩm thỏa mãn; nếu rỗng in `Không có bưu phẩm trong khung giờ này`.
- Khung giờ ngược báo `Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc`.

### Chức năng 5 – Thoát
- Input: chọn 5.
- Output: thông báo thoát và kết thúc chương trình.

## 3. Luồng chương trình

1. Tạo danh sách bưu cục từ `make_offices()`.
2. In menu, nhận lựa chọn.
3. Chọn 1: in tên và số lượng từng bưu cục.
4. Chọn 2: nhập bưu cục, mã, giờ; gọi `receive_item`.
5. Chọn 3: gọi `merge_all`, in bảng kê và tổng số phép so sánh.
6. Chọn 4: tạo bảng kê chung, kiểm tra khung giờ, lọc và in.
7. Chọn 5: thoát; lựa chọn khác thì báo lỗi và quay lại menu.

## 4. Giải thuật merge_two và merge_all

### `merge_two(left, right)`
- Khởi tạo danh sách kết quả rỗng, hai chỉ số i và j bằng 0, bộ đếm so sánh bằng 0.
- Khi cả hai danh sách còn phần tử: tăng bộ đếm một lần và so sánh giờ.
- Nếu `left[i][0] <= right[j][0]`, lấy phần tử bên trái. Nếu không, lấy phần tử bên phải.
- Nối phần còn lại của danh sách chưa hết.
- Trả về danh sách mới và số phép so sánh.

Dùng `<=` giúp phần tử ở danh sách trái được lấy trước khi hai giờ bằng nhau. Vì `merge_all` trộn các bưu cục theo thứ tự từ đầu đến cuối, bưu cục đứng trước được ưu tiên khi cùng giờ. Các phần tử cùng giờ trong một bưu cục cũng giữ nguyên thứ tự ban đầu.

### `merge_all(offices)`
- Bắt đầu `result = []`, `total_comparisons = 0`.
- Duyệt từng bưu cục theo thứ tự.
- Trộn `result` với danh sách của bưu cục hiện tại bằng `merge_two`.
- Cộng số phép so sánh của lần trộn vào tổng.
- Trả về bảng kê mới và tổng số phép so sánh.

## 5. Chạy tay trên dữ liệu mẫu

Lần 1 – Cầu Giấy:
- Trộn `[]` với 3 phần tử.
- Kết quả: VP1001 07:10, VP1003 08:20, VP1005 10:00.
- So sánh: 0.

Lần 2 – Hà Đông:
- Trộn kết quả 3 phần tử với 2 phần tử.
- So sánh: 07:10 với 07:10 (1); 08:20 với 07:10 (2); 08:20 với 09:00 (3); 10:00 với 09:00 (4).
- Kết quả có thứ tự: VP1001 07:10, VP1002 07:10, VP1003 08:20, VP1004 09:00, VP1005 10:00.
- So sánh lần này: 4; lũy kế: 4.

Lần 3 – Long Biên:
- Trộn 5 phần tử với 3 phần tử.
- Các so sánh: 07:10–08:00; 07:10–10:30; 08:20–10:30; 09:00–10:30; 10:00–10:30; sau khi lấy 10:00, phần còn lại của danh sách trái được nối. Tổng lần này là 5.
- Kết quả cuối có 8 bưu phẩm theo giờ tăng dần.
- Tổng so sánh lũy kế theo dữ liệu mẫu này là 9.

Lưu ý: nếu bộ dữ liệu khởi đầu của giảng viên khác, số phép so sánh chạy tay phụ thuộc trực tiếp vào các mốc giờ trong `make_offices()`. Hãy giữ dữ liệu mẫu của starter kit nếu được cung cấp.

## 6. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu merge_all]) --> B[ result rỗng, comparisons = 0 ]
    B --> C{Còn bưu cục?}
    C -- Không --> H[Trả result và tổng so sánh]
    C -- Có --> D[Lấy danh sách bưu phẩm kế tiếp]
    D --> E[Gọi merge_two(result, danh sách)]
    E --> F[Cộng số so sánh]
    F --> C
    H --> G([Kết thúc])
```

## 7. Vì sao thứ tự cùng giờ được bảo đảm?

Trong `merge_two`, điều kiện `left[i][0] <= right[j][0]` chọn phần tử bên trái khi hai giờ bằng nhau. `merge_all` luôn trộn bưu cục theo thứ tự danh sách đầu vào. Do đó, bưu cục xuất hiện trước được ưu tiên trước bưu cục xuất hiện sau. Không dùng mã bưu phẩm để phá hòa vì quy tắc yêu cầu ưu tiên thứ tự bưu cục.

## 8. Số phần tử được chép và cách tối ưu

Giả sử có k bưu cục, mỗi bưu cục có m bưu phẩm. Khi trộn lần lượt:
- Lần 1: chép khoảng m phần tử.
- Lần 2: chép khoảng 2m phần tử.
- ...
- Lần k: chép khoảng km phần tử.

Tổng số phần tử được chép xấp xỉ `m(1 + 2 + ... + k) = mk(k+1)/2`, có bậc `O(k²m)`. Cách này dễ cài đặt nhưng k lớn sẽ chép dữ liệu lặp lại nhiều lần.

Một cách khác là trộn nhiều danh sách đồng thời bằng **min-heap**: đưa phần tử đầu của mỗi bưu cục vào heap, mỗi lần lấy giờ nhỏ nhất rồi đưa phần tử kế tiếp của chính bưu cục đó vào. Cách này có thể giảm thời gian xuống khoảng `O(N log k)` với N là tổng số bưu phẩm, và chỉ cần duy trì tối đa k phần tử trong heap.

## 9. Độ phức tạp

Với k bưu cục, mỗi bưu cục m phần tử:
- Trộn tuần tự: khoảng `O(k²m)` thao tác chép/so sánh trong trường hợp kích thước các danh sách tương đương.
- Bộ nhớ phụ: `O(km)` cho danh sách kết quả trung gian.
- Dùng min-heap: `O(N log k)` thời gian, `O(k)` bộ nhớ heap (không tính danh sách kết quả).

## 10. Chạy kiểm thử

Tại thư mục chứa các file, chạy:

```bash
python kiem_tra.py
```

Chạy chương trình menu:

```bash
python main.py
```
