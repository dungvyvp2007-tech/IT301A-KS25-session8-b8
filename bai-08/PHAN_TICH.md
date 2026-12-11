# Phân tích và thiết kế: quầy thu ngân Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Chuỗi `choice` (`str`) | Gọi chức năng tương ứng từ `1` đến `6` | Nhập ngoài `1..6` (chữ, số âm, rỗng, `> 6`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |
| 1. Xem hai quầy | Không cần nhập thêm | Hai dòng biểu diễn hàng chờ của từng quầy:<br>`Quầy 1: <danh sách node> -> None`<br>`Quầy 2: <danh sách node> -> None` | Nếu quầy rỗng: in `Quầy <k>: None` |
| 2. Khách vào quầy | Chuỗi `lane_text` (`str`: `"1"` hoặc `"2"`) | `Khách số <number> vào quầy <k>.` (tăng `next_number` thêm 1 và nối vào cuối quầy `k`) | Nhập khác `"1"` và `"2"` (kể cả rỗng, `"0"`, `"3"`, chữ): `Lỗi: Quầy phải là 1 hoặc 2` |
| 3. Đóng quầy 2, chuyển khách sang quầy 1 | Chuỗi lựa chọn menu phụ `sub_choice` (`str`: `"1"` hoặc `"2"`) | `Đã chuyển <moved> khách sang quầy 1.` (quầy 1 chứa toàn bộ khách theo thứ tự tăng dần; quầy 2 rỗng) | - Quầy 2 rỗng: `Đã chuyển 0 khách sang quầy 1.`<br>- Quầy 1 rỗng: chuyển toàn bộ node từ quầy 2 sang quầy 1<br>- Nhập menu phụ khác `"1"` và `"2"`: `Lựa chọn không hợp lệ.` |
| 4. Phục vụ khách | Chuỗi `lane_text` (`str`: `"1"` hoặc `"2"`) | `Quầy <k> phục vụ khách số <number>.` (lấy khách đầu hàng ra khỏi quầy `k`) | - Nhập ngoài `"1"`, `"2"`: `Lỗi: Quầy phải là 1 hoặc 2`<br>- Quầy `k` đang trống: `Lỗi: Quầy <k> không có khách` |
| 5. Đo so sánh hai giải pháp | Không cần nhập thêm | Bảng tiêu đề `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` và 3 dòng kết quả cho `n = 500, 1000, 2000` | Không có |
| 6. Thoát | Chuỗi `"6"` (`str`) | `Co.opmart cảm ơn quý khách!` và thoát chương trình | Không có |

## 2. Luồng chương trình

```text
BẮT ĐẦU
  Khởi tạo store = make_store() (Quầy 1: 101->104->105->109, Quầy 2: 103->106->107->108->110, next_number = 111)
  LẶP VÔ HẠN:
    Hiển thị menu chính (1..6)
    Đọc choice = input("Chọn chức năng (1-6): ").strip()

    NẾU choice == "1":
      In "Quầy 1: " + store.lanes[0].to_text()
      In "Quầy 2: " + store.lanes[1].to_text()

    NẾU choice == "2":
      Đọc lane_text = input("Quầy: ")
      THỬ gọi number = join(store, lane_text):
        Kiểm tra lane_text thuộc {"1", "2"} (sai -> ném ValueError)
        Lấy number = store.next_number, tăng store.next_number += 1
        Thêm number vào cuối quầy tương ứng (add_last)
        In "Khách số <number> vào quầy <k>."
      NẾU ValueError as e: In "Lỗi: " + str(e)

    NẾU choice == "3":
      In menu phụ (1. Giải pháp 1, 2. Giải pháp 2)
      Đọc sub_choice
      Nếu sub_choice == "1": moved = merge_v1(store.lanes[0], store.lanes[1]); In "Đã chuyển <moved> khách sang quầy 1."
      Nếu sub_choice == "2": moved = merge_v2(store.lanes[0], store.lanes[1]); In "Đã chuyển <moved> khách sang quầy 1."
      Ngược lại: In "Lựa chọn không hợp lệ."

    NẾU choice == "4":
      Đọc lane_text = input("Quầy: ")
      THỬ gọi number = serve(store, lane_text):
        Kiểm tra lane_text thuộc {"1", "2"} (sai -> ném ValueError)
        Kiểm tra quầy có khách (rỗng -> ném ValueError("Quầy <k> không có khách"))
        Lấy và xóa node đầu hàng (remove_first)
        In "Quầy <k> phục vụ khách số <number>."
      NẾU ValueError as e: In "Lỗi: " + str(e)

    NẾU choice == "5":
      Chạy benchmark((500, 1000, 2000)) và in bảng kết quả

    NẾU choice == "6":
      In "Co.opmart cảm ơn quý khách!"
      THOÁT VÒNG LẶP

    NGƯỢC LẠI:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
KẾT THÚC
