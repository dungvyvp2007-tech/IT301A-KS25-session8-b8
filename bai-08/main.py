"""Chương trình CLI cho Co.opmart Checkout Lanes CLI."""

from __future__ import annotations

from quay_thu_ngan import Store, benchmark_merge, make_store


def print_main_menu() -> None:
    """In menu chính của hệ thống quầy thu ngân."""
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def _parse_lane_number(raw: str) -> int | None:
    """Chuyển chuỗi nhập thành số quầy 1 hoặc 2; trả về None nếu sai."""
    cleaned = raw.strip()
    if cleaned == "1":
        return 1
    if cleaned == "2":
        return 2
    return None


def _handle_view_lanes(store: Store) -> None:
    """Chức năng 1: Xem hai quầy."""
    print(f"Quầy 1: {store.lane1.to_text()}")
    print(f"Quầy 2: {store.lane2.to_text()}")


def _handle_enqueue(store: Store) -> None:
    """Chức năng 2: Khách vào quầy."""
    lane_num = _parse_lane_number(input("Quầy: "))
    if lane_num is None:
        print("Lỗi: Quầy phải là 1 hoặc 2")
        return
    ticket = store.enqueue_customer(lane_num)
    if ticket is not None:
        print(f"Khách số {ticket} vào quầy {lane_num}.")


def _handle_close_lane2(store: Store) -> None:
    """Chức năng 3: Đóng quầy 2, chuyển khách sang quầy 1."""
    print("Chọn giải pháp: 1. Giải pháp 1 | 2. Giải pháp 2")
    method_raw = input("Giải pháp (1-2): ").strip()
    if method_raw not in ("1", "2"):
        print("Lỗi: Giải pháp phải là 1 hoặc 2")
        return
    method = int(method_raw)
    moved = store.close_lane2(method=method)
    print(f"Đã chuyển {moved} khách sang quầy 1.")


def _handle_serve(store: Store) -> None:
    """Chức năng 4: Phục vụ khách ở một quầy."""
    lane_num = _parse_lane_number(input("Quầy: "))
    if lane_num is None:
        print("Lỗi: Quầy phải là 1 hoặc 2")
        return
    ticket = store.serve_customer(lane_num)
    if ticket is None:
        print(f"Quầy {lane_num} đang trống, không có khách để phục vụ.")
        return
    print(f"Đã phục vụ khách số {ticket} tại quầy {lane_num}.")


def _handle_benchmark() -> None:
    """Chức năng 5: Đo so sánh hai giải pháp."""
    rows = benchmark_merge((500, 1000, 2000))
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms_v1, ms_v2 in rows:
        print(f"{n} | {ms_v1:.2f} | {ms_v2:.2f}")


def run_cli(store: Store | None = None) -> None:
    """Chạy vòng lặp chính của chương trình CLI."""
    current_store = store if store is not None else make_store()
    is_first = True

    while True:
        if is_first:
            print_main_menu()
            is_first = False
        else:
            print()
            print("[menu chính]")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            _handle_view_lanes(current_store)
        elif choice == "2":
            _handle_enqueue(current_store)
        elif choice == "3":
            _handle_close_lane2(current_store)
        elif choice == "4":
            _handle_serve(current_store)
        elif choice == "5":
            _handle_benchmark()
        elif choice == "6":
            break
        else:
            print("Lỗi: Chức năng phải từ 1 đến 6")


if __name__ == "__main__":
    run_cli()
