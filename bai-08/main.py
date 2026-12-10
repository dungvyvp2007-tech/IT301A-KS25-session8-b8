"""CLI tương tác cho Co.opmart Checkout Lanes."""

import time

from quay_thu_ngan import Lane, make_store, merge_v1, merge_v2


def print_main_menu():
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def print_merge_menu():
    print("--- Chọn giải pháp chuyển khách ---")
    print("1. Giải pháp 1 (chèn từng khách đúng thứ tự)")
    print("2. Giải pháp 2 (trộn hai danh sách nhanh)")


def _get_max_ticket(lane1, lane2):
    max_val = 100
    for lane in (lane1, lane2):
        current = lane.head
        while current is not None:
            if current.value > max_val:
                max_val = current.value
            current = current.next
    return max_val


def _parse_lane_number(raw):
    cleaned = raw.strip()
    if cleaned == "1":
        return 1
    if cleaned == "2":
        return 2
    return None


def handle_view_lanes(lane1, lane2):
    print(f"Quầy 1: {lane1.to_text()}")
    print(f"Quầy 2: {lane2.to_text()}")


def handle_customer_arrive(lane1, lane2, next_ticket):
    raw_lane = input("Quầy: ")
    lane_num = _parse_lane_number(raw_lane)
    if lane_num is None:
        print("Lỗi: Quầy phải là 1 hoặc 2")
        return next_ticket

    target_lane = lane1 if lane_num == 1 else lane2
    target_lane.add_last(next_ticket)
    print(f"Khách số {next_ticket} vào quầy {lane_num}.")
    return next_ticket + 1


def handle_close_lane2(lane1, lane2):
    print_merge_menu()
    choice = input("Chọn giải pháp (1-2): ").strip()
    if choice == "1":
        moved = merge_v1(lane1, lane2)
        print(f"Đã chuyển {moved} khách sang quầy 1.")
    elif choice == "2":
        moved = merge_v2(lane1, lane2)
        print(f"Đã chuyển {moved} khách sang quầy 1.")
    else:
        print("Lựa chọn không hợp lệ.")


def handle_serve_customer(lane1, lane2):
    raw_lane = input("Quầy: ")
    lane_num = _parse_lane_number(raw_lane)
    if lane_num is None:
        print("Lỗi: Quầy phải là 1 hoặc 2")
        return

    target_lane = lane1 if lane_num == 1 else lane2
    served = target_lane.remove_first()
    if served is None:
        print(f"Quầy {lane_num} đang trống.")
    else:
        print(f"Đã phục vụ khách số {served} ở quầy {lane_num}.")


def handle_benchmark():
    sizes = [500, 1000, 2000]
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n in sizes:
        l1_v1, l2_v1 = Lane(), Lane()
        l1_v2, l2_v2 = Lane(), Lane()
        for i in range(n):
            l1_v1.add_last(i * 2)
            l2_v1.add_last(i * 2 + 1)
            l1_v2.add_last(i * 2)
            l2_v2.add_last(i * 2 + 1)

        t0 = time.perf_counter()
        merge_v1(l1_v1, l2_v1)
        ms_v1 = (time.perf_counter() - t0) * 1000

        t1 = time.perf_counter()
        merge_v2(l1_v2, l2_v2)
        ms_v2 = (time.perf_counter() - t1) * 1000

        print(f"{n} | {ms_v1:.2f} | {ms_v2:.2f}")


def run():
    lane1, lane2 = make_store()
    next_ticket = _get_max_ticket(lane1, lane2) + 1

    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            handle_view_lanes(lane1, lane2)
        elif choice == "2":
            next_ticket = handle_customer_arrive(lane1, lane2, next_ticket)
        elif choice == "3":
            handle_close_lane2(lane1, lane2)
        elif choice == "4":
            handle_serve_customer(lane1, lane2)
        elif choice == "5":
            handle_benchmark()
        elif choice == "6":
            print("Tạm biệt.")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    run()