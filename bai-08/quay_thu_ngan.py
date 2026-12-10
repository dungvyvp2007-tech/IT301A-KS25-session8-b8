"""Module nghiệp vụ cho Co.opmart Checkout Lanes CLI."""

from __future__ import annotations

import time
from typing import Callable


class Node:
    """Nút lưu một khách hàng (số thứ tự) trong danh sách liên kết đơn."""

    def __init__(self, ticket: int, next_node: Node | None = None) -> None:
        self.ticket = ticket
        self.next = next_node


class Lane:
    """Một quầy thu ngân cài đặt bằng danh sách liên kết đơn có head và tail."""

    def __init__(self, lane_id: int) -> None:
        self.lane_id = lane_id
        self.head: Node | None = None
        self.tail: Node | None = None
        self.size: int = 0

    def is_empty(self) -> bool:
        """Kiểm tra quầy có rỗng hay không."""
        return self.head is None

    def add_last(self, ticket: int) -> Node:
        """Thêm khách mới vào cuối quầy và trả về node vừa tạo."""
        new_node = Node(ticket)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return new_node

    def remove_first(self) -> Node | None:
        """Tách và trả về node đầu quầy; trả về None nếu quầy rỗng."""
        if self.head is None:
            return None
        removed = self.head
        self.head = self.head.next
        removed.next = None
        self.size -= 1
        if self.head is None:
            self.tail = None
        return removed

    def sync_tail_and_size(self) -> None:
        """Đồng bộ lại tail và size dựa trên chuỗi node bắt đầu từ head."""
        count = 0
        current = self.head
        prev: Node | None = None
        while current is not None:
            count += 1
            prev = current
            current = current.next
        self.size = count
        if count == 0:
            self.head = None
            self.tail = None
        else:
            self.tail = prev

    def to_text(self) -> str:
        """Chuyển danh sách khách trong quầy thành chuỗi hiển thị."""
        parts: list[str] = []
        current = self.head
        while current is not None:
            parts.append(str(current.ticket))
            current = current.next
        parts.append("None")
        return " -> ".join(parts)


class Store:
    """Quản lý hai quầy thu ngân và bộ cấp số thứ tự khách hàng."""

    def __init__(self, next_ticket: int = 101) -> None:
        self.lane1 = Lane(1)
        self.lane2 = Lane(2)
        self.next_ticket = next_ticket

    def get_lane(self, lane_number: int) -> Lane | None:
        """Trả về đối tượng Lane tương ứng với 1 hoặc 2; None nếu sai."""
        if lane_number == 1:
            return self.lane1
        if lane_number == 2:
            return self.lane2
        return None

    def enqueue_customer(self, lane_number: int) -> int | None:
        """Cấp số tiếp theo và đưa khách vào cuối quầy 1 hoặc 2."""
        lane = self.get_lane(lane_number)
        if lane is None:
            return None
        ticket = self.next_ticket
        self.next_ticket += 1
        lane.add_last(ticket)
        return ticket

    def serve_customer(self, lane_number: int) -> int | None:
        """Phục vụ (lấy ra) khách đầu quầy 1 hoặc 2; trả về None nếu quầy trống."""
        lane = self.get_lane(lane_number)
        if lane is None:
            return None
        removed = lane.remove_first()
        return removed.ticket if removed is not None else None

    def close_lane2(self, method: int = 2) -> int:
        """Đóng quầy 2, chuyển toàn bộ khách sang quầy 1 bằng giải pháp 1 hoặc 2."""
        if method == 1:
            return merge_v1(self.lane1, self.lane2)
        return merge_v2(self.lane1, self.lane2)


def _insert_node_sorted(lane1: Lane, node: Node) -> None:
    """Chèn trực tiếp một node có sẵn vào đúng vị trí tăng dần trên lane1."""
    node.next = None

    # Trường hợp lane1 rỗng
    if lane1.head is None:
        lane1.head = node
        lane1.tail = node
        lane1.size += 1
        return

    # Trường hợp node nhỏ hơn head hiện tại -> chèn đầu
    if node.ticket < lane1.head.ticket:
        node.next = lane1.head
        lane1.head = node
        lane1.size += 1
        return

    # Duyệt tìm vị trí chèn phù hợp
    prev = lane1.head
    curr = lane1.head.next
    while curr is not None and curr.ticket <= node.ticket:
        prev = curr
        curr = curr.next

    prev.next = node
    node.next = curr
    if curr is None:
        lane1.tail = node
    lane1.size += 1


def merge_v1(lane1: Lane, lane2: Lane) -> int:
    """Giải pháp 1: rút từng node đầu lane2 và chèn đúng vị trí vào lane1."""
    moved_count = lane2.size
    if lane2.head is None:
        lane2.head = None
        lane2.tail = None
        lane2.size = 0
        return 0

    while lane2.head is not None:
        node = lane2.remove_first()
        if node is not None:
            _insert_node_sorted(lane1, node)

    lane2.head = None
    lane2.tail = None
    lane2.size = 0
    return moved_count


def merge_v2(lane1: Lane, lane2: Lane) -> int:
    """Giải pháp 2: gộp hai danh sách đã sắp xếp bằng con trỏ O(n + m), không tạo node mới."""
    moved_count = lane2.size
    if lane2.head is None:
        lane2.head = None
        lane2.tail = None
        lane2.size = 0
        return 0

    if lane1.head is None:
        lane1.head = lane2.head
        lane1.tail = lane2.tail
        lane1.size = lane2.size
        lane2.head = None
        lane2.tail = None
        lane2.size = 0
        return moved_count

    # Nút giả tạm thời để nối các node có sẵn mà không tạo node dữ liệu mới
    dummy = Node(0)
    tail_ptr = dummy
    p1: Node | None = lane1.head
    p2: Node | None = lane2.head

    while p1 is not None and p2 is not None:
        if p1.ticket <= p2.ticket:
            tail_ptr.next = p1
            p1 = p1.next
        else:
            tail_ptr.next = p2
            p2 = p2.next
        tail_ptr = tail_ptr.next

    if p1 is not None:
        tail_ptr.next = p1
    elif p2 is not None:
        tail_ptr.next = p2

    lane1.head = dummy.next
    dummy.next = None
    lane1.sync_tail_and_size()

    lane2.head = None
    lane2.tail = None
    lane2.size = 0
    return moved_count


def make_store() -> Store:
    """Khởi tạo siêu thị mẫu với dữ liệu giống màn hình ví dụ."""
    store = Store(next_ticket=111)
    for ticket in (101, 104, 105, 109):
        store.lane1.add_last(ticket)
    for ticket in (103, 106, 107, 108, 110):
        store.lane2.add_last(ticket)
    return store


def _build_pair_of_lanes(n: int) -> tuple[Lane, Lane]:
    """Dựng sẵn hai quầy mỗi quầy n khách tăng dần (ngoài phần đo thời gian)."""
    l1 = Lane(1)
    l2 = Lane(2)
    for i in range(n):
        l1.add_last(i * 2 + 1)
        l2.add_last(i * 2 + 2)
    return l1, l2


def _measure_ms(fn: Callable[[], None]) -> float:
    """Đo thời gian thực thi của hàm fn theo mili-giây (ms)."""
    start = time.perf_counter()
    fn()
    end = time.perf_counter()
    return (end - start) * 1000.0


def benchmark_merge(sizes: tuple[int, ...] = (500, 1000, 2000)) -> list[tuple[int, float, float]]:
    """Đo thời gian gộp của giải pháp 1 và giải pháp 2 cho các kích thước n."""
    results: list[tuple[int, float, float]] = []
    for n in sizes:
        l1_v1, l2_v1 = _build_pair_of_lanes(n)
        l1_v2, l2_v2 = _build_pair_of_lanes(n)

        ms_v1 = _measure_ms(lambda: merge_v1(l1_v1, l2_v1))
        ms_v2 = _measure_ms(lambda: merge_v2(l1_v2, l2_v2))
        results.append((n, ms_v1, ms_v2))
    return results
