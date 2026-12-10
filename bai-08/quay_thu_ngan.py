"""Module quản lý quầy thu ngân Co.opmart bằng danh sách liên kết đơn."""


class Node:
    """Node trong danh sách liên kết đơn lưu số thứ tự khách hàng."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Lane:
    """Quầy thu ngân dạng danh sách liên kết đơn có head, tail và size."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_last(self, value):
        """Thêm một khách vào cuối quầy trong O(1)."""
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Nối trực tiếp vào sau tail hiện tại rồi dời tail sang node mới
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def remove_first(self):
        """Phục vụ (gỡ) khách ở đầu quầy, trả về số thứ tự hoặc None nếu quầy rỗng."""
        if self.head is None:
            return None
        removed = self.head
        self.head = removed.next
        removed.next = None
        if self.head is None:
            # Quầy vừa hết khách nên tail cũng trở về None
            self.tail = None
        self.size -= 1
        return removed.value

    def to_text(self):
        """Trả về chuỗi biểu diễn các số thứ tự trong quầy."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        parts.append("None")
        return " -> ".join(parts)


def _insert_node_sorted(lane, node):
    """Chèn một Node có sẵn vào lane đã sắp xếp tăng dần (không tạo Node mới)."""
    node.next = None

    if lane.head is None:
        # Lane đang rỗng: node trở thành cả head lẫn tail
        lane.head = node
        lane.tail = node
        lane.size += 1
        return

    if node.value < lane.head.value:
        # Chèn vào đầu lane (Bẫy 1: nhỏ hơn mọi phần tử hiện có)
        node.next = lane.head
        lane.head = node
        lane.size += 1
        return

    if node.value >= lane.tail.value:
        # Nối vào cuối lane (Bẫy 1: lớn hơn hoặc bằng tail hiện có)
        lane.tail.next = node
        lane.tail = node
        lane.size += 1
        return

    # Tìm vị trí giữa danh sách để nối node vào sau prev
    prev = lane.head
    while prev.next is not None and prev.next.value <= node.value:
        prev = prev.next

    node.next = prev.next
    prev.next = node
    lane.size += 1


def merge_v1(lane1, lane2):
    """Giải pháp 1: chèn từng node của lane2 vào đúng vị trí tăng dần trên lane1."""
    moved_count = lane2.size
    if lane2.head is None:
        return 0

    current = lane2.head
    while current is not None:
        next_node = current.next
        current.next = None
        _insert_node_sorted(lane1, current)
        current = next_node

    # Làm rỗng hoàn toàn lane2 sau khi chuyển hết node
    lane2.head = None
    lane2.tail = None
    lane2.size = 0
    return moved_count


def merge_v2(lane1, lane2):
    """Giải pháp 2: trộn hai danh sách tăng dần bằng con trỏ dummy trong O(n + m)."""
    moved_count = lane2.size
    if lane2.head is None:
        return 0

    if lane1.head is None:
        # lane1 rỗng: chuyển toàn bộ chuỗi node và head/tail từ lane2 sang
        lane1.head = lane2.head
        lane1.tail = lane2.tail
        lane1.size = lane2.size
        lane2.head = None
        lane2.tail = None
        lane2.size = 0
        return moved_count

    dummy = Node(0)
    last = dummy
    p1 = lane1.head
    p2 = lane2.head

    while p1 is not None and p2 is not None:
        if p1.value <= p2.value:
            # Gắn node từ lane1 vào cuối chuỗi kết quả
            last.next = p1
            p1 = p1.next
        else:
            # Gắn node từ lane2 vào cuối chuỗi kết quả
            last.next = p2
            p2 = p2.next
        last = last.next

    # Nối phần còn lại của danh sách chưa duyệt hết
    if p1 is not None:
        last.next = p1
    else:
        last.next = p2

    # Cập nhật head và tìm tail mới cho lane1
    lane1.head = dummy.next
    while last.next is not None:
        last = last.next
    lane1.tail = last
    lane1.size += moved_count

    # Làm rỗng hoàn toàn lane2
    lane2.head = None
    lane2.tail = None
    lane2.size = 0
    return moved_count


def make_store():
    """Tạo dữ liệu siêu thị mẫu với quầy 1 và quầy 2."""
    lane1 = Lane()
    for ticket in [101, 104, 105, 109]:
        lane1.add_last(ticket)

    lane2 = Lane()
    for ticket in [103, 106, 107, 108, 110]:
        lane2.add_last(ticket)

    return lane1, lane2