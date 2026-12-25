# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Xem bảng giá | Không nhập thêm (items hiện tại) | Danh sách đánh số 1..n dạng <stt>. <tên> - <giá> đ, xếp giá tăng dần, cùng giá theo tên | Không có lỗi nhập; bảng gốc items không bị đổi thứ tự |
| 2\. Thêm sản phẩm | name (str), price_text (str) | Đã thêm <tên đã strip> | Lỗi: Tên sản phẩm không được để trống; Lỗi: Sản phẩm đã có: <tên>; Lỗi: Giá phải là số nguyên từ 1000 đến 5000000 |
| 3\. Đổi giá | name (str), price_text (str) | Đã đổi giá <tên gốc>: <cũ> -> <mới> | Lỗi: Không có sản phẩm <tên>; Lỗi: Giá phải là số nguyên từ 1000 đến 5000000 |
| 4\. Xem k sản phẩm rẻ nhất | k_text (str) | Danh sách 1..k dạng <stt>. <tên> - <giá> đ | Lỗi: Số sản phẩm phải từ 1 đến <n> |
| 5\. Thoát | Lựa chọn 5 | Đang có <n> sản phẩm. Tạm biệt! | Nhập sai menu (9, rỗng, chữ): Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo items = make_items().
2. Vào vòng lặp while True:
   * Gọi show_menu().
   * Đọc choice = input("Chọn chức năng (1-5): ").strip().
   * Nếu choice == "1": gọi show_rows(merge_sort_items(items)).
   * Nếu choice == "2": đọc name, price_text; gọi add_item(items, name, price_text), in Đã thêm <tên>. Bắt ValueError -> in Lỗi: <msg>.
   * Nếu choice == "3": đọc name, price_text; gọi update_price(items, name, price_text), in Đã đổi giá <tên>: <cũ> -> <mới>. Bắt ValueError -> in Lỗi: <msg>.
   * Nếu choice == "4": đọc k_text; gọi cheapest(items, k_text), in bằng show_rows(...). Bắt ValueError -> in Lỗi: <msg>.
   * Nếu choice == "5": in Đang có <len(items)> sản phẩm. Tạm biệt! rồi break.
   * Khác: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

### Các bước giải thuật

* B1 (Cơ sở): Nếu len(items) <= 1, trả về bản sao mới list(items) (không trả lại chính tham chiếu items).
* B2 (Chia): Tính mid = len(items) // 2.
* B3 & B4 (Xếp hai nửa): Gọi đệ quy left = merge_sort_items(items\[:mid\]) và right = merge_sort_items(items\[mid:\]).
* B5 (Trộn): Dùng hai con trỏ i = 0, j = 0 trên left và right; nếu comes_first(left\[i\], right\[j\]) thì append left\[i\], tăng i; ngược lại append right\[j\], tăng j. Nối phần còn lại của left hoặc right.

### Lưu đồ (dạng văn bản)

\[Bắt đầu: merge_sort_items(items)\] | v <len(items) <= 1?> --Đúng--> \[Trả về list(items)\] | Sai v \[mid = len(items) // 2\] | v \[left = merge_sort_items(items\[:mid\])\] \[right = merge_sort_items(items\[mid:\])\] | v \[Trộn 2 mảng đã xếp theo comes_first\] | v \[Trả về merged\]

### Cây chia và các lần trộn trên 6 sản phẩm mẫu

Gọi tắt: Sữa(32k), Gạo(165k), Nước(39k), Dầu(52k), Mì(105k), Bánh(39k).

* Chia:
  * Cấp 0: \[Sữa(32k), Gạo(165k), Nước(39k), Dầu(52k), Mì(105k), Bánh(39k)\] (len 6, mid 3)
  * Cấp 1: \[Sữa(32k), Gạo(165k), Nước(39k)\] | \[Dầu(52k), Mì(105k), Bánh(39k)\]
  * Cấp 2: \[Sữa(32k)\] + \[Gạo(165k), Nước(39k)\] | \[Dầu(52k)\] + \[Mì(105k), Bánh(39k)\]
  * Cấp 3: \[Gạo(165k)\] + \[Nước(39k)\] | \[Mì(105k)\] + \[Bánh(39k)\]
* Trộn (tính ổn định giữ Bánh(39k) trước Nước(39k)):
  * \[Gạo(165k)\] + \[Nước(39k)\] -> \[Nước(39k), Gạo(165k)\]
  * \[Sữa(32k)\] + \[Nước(39k), Gạo(165k)\] -> \[Sữa(32k), Nước(39k), Gạo(165k)\]
  * \[Mì(105k)\] + \[Bánh(39k)\] -> \[Bánh(39k), Mì(105k)\]
  * \[Dầu(52k)\] + \[Bánh(39k), Mì(105k)\] -> \[Bánh(39k), Dầu(52k), Mì(105k)\]
  * Trộn cuối -> \[Sữa(32k), Bánh(39k), Nước(39k), Dầu(52k), Mì(105k), Gạo(165k)\]

## 4. Ba câu hỏi kiểm tra đệ quy

1. Trường hợp cơ sở là gì và có chạm tới không? len(items) <= 1, trả về list(items). Mỗi lần gọi chia đôi độ dài nên luôn chạm tới 0 hoặc 1.
2. Bài toán nhỏ hơn có cùng bản chất không? Có, items\[:mid\] và items\[mid:\] là hai danh sách con cùng kiểu (tên, giá).
3. Kết hợp nghiệm con có ra nghiệm đúng không? Có, vì hai nửa đã được xếp theo (giá, tên) nên phép trộn hai con trỏ với comes_first (ưu tiên <= cho left) bảo toàn cả thứ tự và tính ổn định.

Nếu viết cơ sở là len(items) == 1: Khi truyền danh sách rỗng \[\], mid = 0, items\[:0\] và items\[0:\] đều là \[\], dẫn đến đệ quy vô hạn (RecursionError).

## 5. Big-O và so sánh với Selection sort

* Merge sort: Thời gian $O(n \log n)$ ở mọi trường hợp; bộ nhớ phụ $O(n)$ do tạo các list mới khi chia và trộn.
* Selection sort: Thời gian $O(n^2)$ ở mọi trường hợp.
* Với $n = 50{,}000$: Selection sort thực hiện cỡ $\frac{n(n-1)}{2} \approx 1{,}25 \times 10^9$ phép so sánh (rất chậm, vượt ngưỡng vài giây), còn Merge sort chỉ khoảng $n \log_2 n \approx 7{,}8 \times 10^5$ đơn vị công việc (hoàn thành dưới 3 giây).
