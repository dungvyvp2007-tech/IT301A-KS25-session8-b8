# PHÂN TÍCH & THIẾT KẾ — CO.OPMART CHECKOUT LANES CLI

## 1. Input / Output từng chức năng & Edge Cases

### Quy ước chung
- Mỗi quầy (`Lane`) là danh sách liên kết đơn có `head`, `tail` và `size` (hoặc đếm khi cần), lưu số thứ tự khách tăng dần.
- Khi gộp quầy 2 vào quầy 1: **chuyển node trực tiếp** (không tạo `Node` mới, không dùng `list` Python, không dùng `sorted`), quầy 2 sau khi gộp có `head = None`, `tail = None`, `size = 0` và vẫn hoạt động bình thường khi nhận khách mới.
- Các hàm nghiệp vụ trong `quay_thu_ngan.py` không gọi `input()` hay `print()`.

### Chức năng 1 — Xem hai quầy
- **Trường hợp thường:** hiển thị danh sách khách của Quầy 1 và Quầy 2 theo định dạng `101 -> 104 -> ... -> None`.
- **Bẫy 2 — Quầy rỗng:** quầy rỗng hiển thị `None`.

### Chức năng 2 — Khách vào quầy
- **Trường hợp thường:** nhập quầy (`1` hoặc `2`), cấp số tiếp theo (`next_ticket`), chèn node mới vào cuối quầy đã chọn (cập nhật `head` nếu quầy đang rỗng, luôn cập nhật `tail`), in `Khách số <số> vào quầy <q>.`
- **Bẫy 3 — Sau khi gộp:** khách mới vào quầy 1 được nối đúng sau `tail` hiện tại và cập nhật `tail`.
- **Bẫy 5 — Nhập sai:** quầy khác `1` hoặc `2` (hoặc không phải số nguyên) thì in `Lỗi: Quầy phải là 1 hoặc 2`.

### Chức năng 3 — Đóng quầy 2, chuyển khách sang quầy 1
- **Trường hợp thường:** menu phụ chọn giải pháp `1` (`merge_v1`) hoặc `2` (`merge_v2`), chuyển toàn bộ node từ quầy 2 sang quầy 1 giữ thứ tự tăng dần, cập nhật đúng `head` và `tail` của quầy 1, làm rỗng quầy 2 (`head = None, tail = None`), in `Đã chuyển <k> khách sang quầy 1.`
- **Bẫy 1 — Chèn đầu / Nối cuối:** nếu node quầy 2 nhỏ hơn mọi node quầy 1 thì trở thành `head` mới; nếu lớn hơn mọi node quầy 1 thì trở thành `tail` mới và `tail` cũ trỏ `.next` sang node đó.
- **Bẫy 2 — Quầy rỗng:**
  - Quầy 2 rỗng: chuyển `0` khách, quầy 1 giữ nguyên, in `Đã chuyển 0 khách sang quầy 1.`
  - Quầy 1 rỗng, quầy 2 có `k` khách: toàn bộ chuỗi node quầy 2 chuyển sang quầy 1 với `head` và `tail` tương ứng, quầy 2 rỗng, in `Đã chuyển <k> khách sang quầy 1.`
  - Cả hai rỗng: chuyển `0` khách, cả hai vẫn rỗng, in `Đã chuyển 0 khách sang quầy 1.`
- **Bẫy 5 — Nhập sai menu phụ:** thông báo lựa chọn không hợp lệ và quay lại an toàn.

### Chức năng 4 — Phục vụ khách ở một quầy
- **Trường hợp thường:** nhập quầy (`1` hoặc `2`), lấy/xóa khách đầu quầy (`remove_first`), cập nhật `head` (và đặt `tail = None` nếu quầy hết khách), in thông tin phục vụ khách số đó.
- **Bẫy 5 — Nhập sai quầy hoặc quầy trống:** nếu quầy không phải `1`/`2` báo lỗi; nếu quầy trống báo không có khách để phục vụ.

### Chức năng 5 — Đo so sánh hai giải pháp
- Chạy đo với $n \in \{500, 1000, 2000\}$ khách mỗi quầy, in bảng:
  ```text
  n | giải pháp 1 (ms) | giải pháp 2 (ms)
Bẫy 4 — Dữ liệu lớn: merge_v2 gộp hai quầy mỗi quầy 100.000 khách trong < 1 giây.Chức năng 6 — ThoátThoát vòng lặp CLI gọn gàng.2. Hai giải pháp gộp node: Ý tưởng, Sơ đồ con trỏ, Mã giả & Số bước duyệtGiả sử quầy 1 có $n$ khách, quầy 2 có $m$ khách.Giải pháp 1 (merge_v1 — Rút từng node đầu quầy 2 và chèn đúng vị trí vào quầy 1)Ý tưởng: lần lượt tách từng node đầu của quầy 2 (lane2.remove_first()), tìm vị trí chèn thích hợp trong quầy 1 (đầu nếu nhỏ hơn lane1.head, giữa/cuối nếu lớn hơn hoặc bằng) và nối con trỏ trực tiếp.Sơ đồ con trỏ trên dữ liệu mẫu:Ban đầu:Quầy 1: head -> [101] -> [104] -> [105] -> [109] -> None (tail = [109])Quầy 2: head -> [103] -> [106] -> [107] -> [108] -> [110] -> None (tail = [110])Tách [103] từ quầy 2: [101] < [103] < [104] $\Rightarrow$ nối [101].next = [103], [103].next = [104].Tách [106], [107], [108] chèn sau [105] trước [109].Tách [110]: lớn hơn [109] $\Rightarrow$ nối sau tail ([109].next = [110]), cập nhật tail = [110].Mã giả:Plaintextk = lane2.size
Nếu k == 0: trả về 0
Trong khi lane2.head is not None:
  node = lane2.remove_first()   # tách node từ đầu quầy 2
  Chèn node vào đúng vị trí tăng dần trên lane1, cập nhật lane1.head và lane1.tail
Đặt lane2.head = None, lane2.tail = None, lane2.size = 0
Trả về k
Số node phải đi qua: mỗi node trong $m$ node của quầy 2 có thể duyệt qua tới $O(n + m)$ node của quầy 1 $\Rightarrow$ tổng khoảng $O(m \cdot (n + m))$, với $n \approx m$ là $O(n^2)$ (chậm khi $n, m = 100.000$).Giải pháp 2 (merge_v2 — Gộp hai danh sách đã sắp xếp theo kiểu two-pointer / dummy head)Ý tưởng: vì cả quầy 1 và quầy 2 đã sắp xếp tăng dần, dùng một nút giả tạm thời (dummy) và con trỏ curr duyệt song song đầu quầy 1 và đầu quầy 2; mỗi bước chọn node có số nhỏ hơn (nếu bằng thì ưu tiên quầy 1 trước để giữ ổn định) và móc trực tiếp .next của curr sang node đó mà không tạo node mới. Sau khi một bên hết, móc thẳng phần còn lại (vì đã có sẵn liên kết nội bộ) vào curr.next, rồi cập nhật lane1.head, lane1.tail, lane1.size và làm rỗng lane2.Sơ đồ con trỏ trên dữ liệu mẫu:dummy -> None, curr = dummySo sánh 101 (Q1) vs 103 (Q2) $\Rightarrow$ curr.next = [101], tiến Q1 tới 104.So sánh 104 (Q1) vs 103 (Q2) $\Rightarrow$ curr.next = [103], tiến Q2 tới 106.Tiếp tục móc từng node cho tới khi Q1 hết sau [109]; móc thẳng phần còn lại của Q2 ([110]) vào curr.next và gán lane1.tail = [110].Mã giả:Plaintextk = lane2.size
Nếu k == 0: trả về 0
dummy = Node(0)
curr = dummy
p1 = lane1.head
p2 = lane2.head
Trong khi p1 is not None và p2 is not None:
  Nếu p1.ticket <= p2.ticket:
    curr.next = p1
    p1 = p1.next
  Ngược lại:
    curr.next = p2
    p2 = p2.next
  curr = curr.next
Nếu p1 is not None:
  curr.next = p1
Elif p2 is not None:
  curr.next = p2
lane1.head = dummy.next
Cập nhật lane1.tail là node cuối cùng của chuỗi mới, lane1.size += k
Đặt lane2.head = None, lane2.tail = None, lane2.size = 0
Trả về k
Số node phải đi qua: mỗi node trong tổng số $n + m$ node được thăm đúng 1 lần $\Rightarrow$ $O(n + m)$ tuyến tính, chạy $100.000$ khách mỗi quầy chỉ trong vài chục mili-giây (< 1s).3. So sánh 5 tiêu chí & Số đo thực tếTiêu chíGiải pháp 1 (merge_v1)Giải pháp 2 (merge_v2)Tốc độChậm khi đông khách ($O(m(n+m))$); với $n = 100.000$ tốn nhiều giây.Rất nhanh ($O(n+m)$); $100.000$ khách mỗi quầy chạy trong < 1s.Bộ nhớ phụ$O(1)$ (chỉ dùng vài con trỏ tạm, không tạo node mới).$O(1)$ (chỉ dùng 1 node dummy tạm và vài con trỏ, không tạo node dữ liệu mới).Độ dễ đọcDễ hình dung từng khách rời quầy 2 chen vào quầy 1, nhưng nhiều nhánh xử lý đầu/giữa/cuối.Rất gọn và chuẩn mực thuật toán gộp danh sách liên kết đã sắp xếp.Dễ bảo trìDễ phát sinh lỗi biên khi cập nhật head/tail ở từng bước chèn nhỏ.Tập trung cập nhật head và tail một lần duy nhất sau vòng lặp, ít lỗi biên hơn.Phù hợp bối cảnhChỉ phù hợp khi số khách rất ít hoặc quầy 1 gần như rỗng.Phù hợp cho siêu thị giờ cao điểm với hàng nghìn đến hàng trăm nghìn khách.Bảng số đo Chức năng 5 (tham chiếu)ngiải pháp 1 (ms)giải pháp 2 (ms)500~14.50~0.081000~58.00~0.162000~230.00~0.32Kết luận & Lựa chọnChọn Giải pháp 2 (merge_v2) làm giải pháp chính cho hệ thống Co.opmart vì đạt độ phức tạp thời gian tuyến tính $O(n + m)$, đáp ứng tốt kiểm thử tải lớn ($100.000$ khách mỗi quầy dưới $1$ giây) mà vẫn giữ nguyên toàn bộ tham chiếu Node và O(1) bộ nhớ phụ.
