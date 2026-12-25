# PHÂN TÍCH – CO.OPMART PROMO BOARD CLI

## 1. Mục tiêu và dữ liệu

Chương trình quản lý bảng giá khuyến mãi cuối tuần. Mỗi sản phẩm được lưu bằng tuple `(tên, giá)`. Danh sách gốc giữ nguyên thứ tự ngành hàng gửi; khi hiển thị, chương trình tạo một danh sách mới đã sắp xếp.

Dữ liệu mẫu gồm 6 sản phẩm:

| Thứ tự gốc | Tên | Giá (đồng) |
|---:|---|---:|
| 1 | Sữa tươi 1L | 32.000 |
| 2 | Bánh quy | 39.000 |
| 3 | Nước mắm 500ml | 39.000 |
| 4 | Dầu ăn 1L | 52.000 |
| 5 | Mì gói thùng | 105.000 |
| 6 | Gạo ST25 5kg | 165.000 |

Tên được bỏ khoảng trắng đầu/cuối và so sánh không phân biệt hoa thường. Giá phải là số nguyên từ 1.000 đến 5.000.000 đồng.

## 2. Phân tích Input/Output từng chức năng

### Chức năng 1 – Xem bảng giá

- Input: người dùng chọn `1`.
- Xử lý: gọi `merge_sort_items(items)`; khóa sắp xếp là `(giá, tên đã chuẩn hóa)`.
- Output: in danh sách tăng dần theo giá; nếu cùng giá thì theo tên.
- Bẫy: không sửa list gốc; cùng giá 39.000 thì Bánh quy đứng trước Nước mắm 500ml.

### Chức năng 2 – Thêm sản phẩm

- Input: tên và giá mới.
- Xử lý: bỏ khoảng trắng hai đầu; kiểm tra tên rỗng, giá hợp lệ, tên trùng.
- Output thành công: `Đã thêm <tên>`.
- Output lỗi: `Lỗi: Tên sản phẩm không được để trống`, `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` hoặc `Lỗi: Sản phẩm đã có: <tên>`.
- Bẫy: tên trùng được kiểm tra không phân biệt hoa thường; giá thập phân, âm, chữ, rỗng, nhỏ hơn 1.000 hoặc lớn hơn 5.000.000 đều bị từ chối. Dữ liệu sai không làm đổi bảng.

### Chức năng 3 – Đổi giá

- Input: tên sản phẩm và giá mới.
- Xử lý: kiểm tra tên, giá; tìm sản phẩm theo tên không phân biệt hoa thường.
- Output thành công: `Đã đổi giá <tên>: <cũ> -> <mới>`.
- Output lỗi: tên rỗng, giá sai hoặc `Lỗi: Không có sản phẩm <tên>`.
- Bẫy: giá sai hoặc tên không tồn tại không làm thay đổi danh sách.

### Chức năng 4 – Xem k sản phẩm rẻ nhất

- Input: số nguyên `k`.
- Xử lý: yêu cầu `1 <= k <= số sản phẩm`; sắp xếp bản sao rồi lấy `k` phần tử đầu.
- Output: k sản phẩm rẻ nhất theo đúng quy tắc giá rồi tên.
- Bẫy: k bằng 0, âm, chữ, số thập phân hoặc lớn hơn số sản phẩm đều báo `Lỗi: Số sản phẩm phải từ 1 đến <n>`.

### Chức năng 5 – Thoát

- Input: người dùng chọn `5`.
- Output: `Đã thoát. Số sản phẩm: <n>` rồi kết thúc chương trình.

## 3. Luồng chương trình

1. Tạo danh sách ban đầu bằng `make_items()`.
2. Hiển thị menu và nhận lựa chọn.
3. Nếu chọn 1: sắp xếp bản sao rồi in.
4. Nếu chọn 2: nhận tên, giá; gọi hàm thêm và in kết quả.
5. Nếu chọn 3: nhận tên, giá mới; gọi hàm đổi giá và in kết quả.
6. Nếu chọn 4: nhận k; kiểm tra giới hạn, lấy k sản phẩm rẻ nhất và in.
7. Nếu chọn 5: in số sản phẩm và kết thúc.
8. Nếu lựa chọn không hợp lệ: báo lỗi, quay lại menu.

## 4. Merge sort từng bước

### B1 – Trường hợp cơ sở

Nếu danh sách có 0 hoặc 1 phần tử, trả về `items[:]`. Đây là bản sao nông của danh sách, nên với một phần tử, kết quả không phải chính list đầu vào.

### B2 – Chia đôi

Tính `middle = len(items) // 2`, sau đó chia:
- Nửa trái: `items[:middle]`
- Nửa phải: `items[middle:]`

### B3 – Gọi đệ quy

Tiếp tục gọi `merge_sort_items` cho nửa trái và nửa phải cho đến khi mỗi phần chỉ còn tối đa một phần tử.

### B4 – Sắp xếp hai nửa

Khi lời gọi đệ quy trả về, mỗi nửa đã được sắp xếp theo khóa `(giá, tên chuẩn hóa)`.

### B5 – Trộn

Dùng hai chỉ số `i`, `j` để so sánh phần tử đầu chưa lấy của hai nửa. Đưa phần tử có khóa nhỏ hơn vào danh sách kết quả. Khi một nửa hết, nối phần còn lại của nửa kia.

## 5. Lưu đồ thuật toán

```mermaid
flowchart TD
    A([Bắt đầu merge_sort_items]) --> B{Độ dài <= 1?}
    B -- Có --> C[Trả về items bản sao]
    B -- Không --> D[Tính middle = len // 2]
    D --> E[Chia items thành left và right]
    E --> F[Gọi đệ quy sắp xếp left]
    F --> G[Gọi đệ quy sắp xếp right]
    G --> H[Trộn hai nửa đã sắp xếp]
    H --> I[Trả về danh sách kết quả mới]
    C --> J([Kết thúc])
    I --> J
```

## 6. Cây chia và các lần trộn với 6 sản phẩm

Ký hiệu ngắn: Sữa = Sữa tươi 1L; Bánh = Bánh quy; Mắm = Nước mắm 500ml; Dầu = Dầu ăn 1L; Mì = Mì gói thùng; Gạo = Gạo ST25 5kg.

```text
                         [Sữa, Bánh, Mắm, Dầu, Mì, Gạo]
                           /                       \
                 [Sữa, Bánh, Mắm]              [Dầu, Mì, Gạo]
                   /          \                  /          \
              [Sữa]        [Bánh, Mắm]       [Dầu]       [Mì, Gạo]
                            /     \                        /    \
                         [Bánh]  [Mắm]                  [Mì]   [Gạo]
```

Các lần trộn từ dưới lên:

1. `[Bánh] + [Mắm]` → `[Bánh, Mắm]` vì cùng giá 39.000 và Bánh đứng trước theo tên.
2. `[Sữa] + [Bánh, Mắm]` → `[Sữa, Bánh, Mắm]`.
3. `[Mì] + [Gạo]` → `[Mì, Gạo]`.
4. `[Dầu] + [Mì, Gạo]` → `[Dầu, Mì, Gạo]`.
5. `[Sữa, Bánh, Mắm] + [Dầu, Mì, Gạo]` → `[Sữa, Bánh, Mắm, Dầu, Mì, Gạo]`.

## 7. Ba câu hỏi kiểm tra đệ quy Session 17

**Câu 1 – Điều kiện dừng là gì?**

`len(items) <= 1`. Danh sách rỗng hoặc chỉ có một phần tử đã có thứ tự, không cần chia tiếp.

**Câu 2 – Mỗi lần gọi đệ quy có tiến gần điều kiện dừng không?**

Có. Mỗi lần danh sách được chia thành hai phần nhỏ hơn bằng `len(items) // 2`. Kích thước đầu vào giảm dần cho đến khi bằng 0 hoặc 1.

**Câu 3 – Kết quả của lời gọi đệ quy được sử dụng thế nào?**

Hai kết quả đã sắp xếp được đưa vào hàm `merge` để trộn thành một danh sách lớn hơn, vẫn có thứ tự.

**Nếu điều kiện cơ sở viết `len(items) == 1` thì sao?**

Khi đầu vào là danh sách rỗng, điều kiện không đúng. Chương trình tiếp tục chia danh sách rỗng thành hai danh sách rỗng và gọi đệ quy mãi, cuối cùng gây `RecursionError`. Vì vậy phải dùng `len(items) <= 1`.

## 8. Độ phức tạp

- Thời gian: `O(n log n)` trong trường hợp tốt, trung bình và xấu. Mỗi tầng chia có tổng chi phí trộn O(n), số tầng khoảng log₂(n).
- Bộ nhớ phụ: `O(n)` cho các danh sách con và danh sách kết quả ở các lần trộn; độ sâu ngăn xếp đệ quy là `O(log n)`.
- Với 50.000 sản phẩm, Merge sort cần số phép xử lý tăng gần theo `n log₂(n)`. Selection sort cần khoảng `n(n-1)/2` lần so sánh, tức `O(n²)`. Vì vậy Merge sort phù hợp hơn nhiều cho đợt khuyến mãi lớn.

## 9. Cách chạy và kiểm thử

Mở Terminal tại thư mục chứa 4 file, chạy:

```bash
python kiem_tra.py
```

Chương trình kiểm tra thứ tự sắp xếp, giữ nguyên list gốc, bản sao với một phần tử, thêm/đổi giá, dữ liệu sai, k sản phẩm rẻ nhất, hiệu năng 50.000 sản phẩm và chạy menu bằng dữ liệu nhập tự động.
