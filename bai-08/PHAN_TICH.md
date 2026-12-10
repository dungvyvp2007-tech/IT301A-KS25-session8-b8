PHAN TICH VA THIET KE: CO.OPMART CHECKOUT LANES CLI

1. INPUT / OUTPUT

Lop Lane (danh sach lien ket don co head, tail, size; khong dung list Python de luu):
- add_last(value):
  + Dau vao: value (int)
  + Truong hop hop le: them node moi o cuoi trong O(1) nho tail, cap nhat head/tail/size.
  + Bay 1: khi them vao cuoi, tail moi tro thanh node vua them.
- remove_first():
  + Dau vao: khong co (dung self)
  + Truong hop hop le: go node dau, cap nhat head (va tail = None neu rong), giam size, tra ve value.
  + Bay 2 & Bay 5: neu quay rong, tra ve None va khong bao loi.
- to_text():
  + Dau vao: khong co (dung self)
  + Truong hop hop le: duyet tu head theo next, tra ve chuoi dang "101 -> 104 -> None".

Cac ham gop (quay_thu_ngan.py):
- merge_v1(lane1, lane2) va merge_v2(lane1, lane2):
  + Dau vao: lane1 (Lane), lane2 (Lane)
  + Truong hop hop le: chuyen nguyen cac node tu lane2 sang lane1 theo thu tu tang dan (khong tao node moi, khong dung list, khong dung sorted), lam rong lane2 (head = None, tail = None, size = 0), tra ve so khach da chuyen k (int).
  + Bay 1: khach lane2 nho hon lane1.head tro thanh head moi; lon hon lane1.tail thi cap nhat lane1.tail moi.
  + Bay 2: lane2 rong tra ve 0; lane1 rong nhan het node tu lane2; sau khi gop lane2 rong va van nhan khach moi binh thuong.
  + Bay 3 & Bay 4: giu nguyen node; them khach vao lane1 sau khi gop noi dung sau tail; merge_v2 gop hai quay 100.000 khach trong duoi 1 giay.

Cac chuc nang CLI (main.py):
- Chuc nang 1 (Xem hai quay): in "Quay 1: <to_text()>" va "Quay 2: <to_text()>".
- Chuc nang 2 (Khach vao quay): nhap quay ("1" hoac "2"), cap so tiep theo, them vao quay, in "Khach so <so> vao quay <quay>.". Bay 5: nhap quay khac 1/2 in "Loi: Quay phai la 1 hoac 2".
- Chuc nang 3 (Dong quay 2, chuyen khach sang quay 1): mo menu phu chon giai phap 1 hoac 2, goi merge_v1 hoac merge_v2, in "Da chuyen <k> khach sang quay 1.". Bay 5: nhap sai menu phu in thong bao loi va quay lai menu chinh.
- Chuc nang 4 (Phuc vu khach): nhap quay ("1" hoac "2"), goi remove_first(); in so khach duoc phuc vu hoac thong bao quay rong (Bay 5).
- Chuc nang 5 (Do so sanh hai giai phap): do voi n = 500, 1000, 2000 khach moi quay, in bang n | giai phap 1 (ms) | giai phap 2 (ms).
- Chuc nang 6 (Thoat): in loi chao va dung vong lap.
- Nhap sai menu chinh (Bay 5): in thong bao loi va in lai menu chinh.

Luong chuong trinh (ma gia):
KHOI TAO lane1, lane2 <- make_store()
next_ticket <- so_lon_nhat(lane1, lane2) + 1
LAP VO HAN:
    IN menu chinh (1..6)
    NHAP chon
    NEU chon == "1":
        IN "Quay 1: " + lane1.to_text(); IN "Quay 2: " + lane2.to_text()
    NGUOC LAI NEU chon == "2":
        NHAP quay
        NEU quay khong phai "1" hoac "2": IN "Loi: Quay phai la 1 hoac 2"
        NGUOC LAI: them next_ticket vao quay tuong ung; tang next_ticket; IN thong bao
    NGUOC LAI NEU chon == "3":
        IN menu phu (1, 2); NHAP sub
        NEU sub == "1": k <- merge_v1(lane1, lane2); IN "Da chuyen " + k + " khach sang quay 1."
        NGUOC LAI NEU sub == "2": k <- merge_v2(lane1, lane2); IN "Da chuyen " + k + " khach sang quay 1."
        NGUOC LAI: IN lua chon khong hop le
    NGUOC LAI NEU chon == "4":
        NHAP quay
        NEU quay khong phai "1" hoac "2": IN "Loi: Quay phai la 1 hoac 2"
        NGUOC LAI: goi remove_first(); IN ket qua hoac quay rong
    NGUOC LAI NEU chon == "5":
        voi n trong [500, 1000, 2000]: do thoi gian merge_v1 va merge_v2 (ms); IN bang
    NGUOC LAI NEU chon == "6":
        IN loi chao; THOAT
    NGUOC LAI:
        IN lua chon khong hop le


2. HAI GIAI PHAP

Giai phap 1 (merge_v1 - Chen tung node cua quay 2 vao dung vi tri tren quay 1):
- Y tuong: Lay lan luot tung node tu dau lane2 va duyet tu dau lane1 den vi tri chen phu hop de noi node do vao (khong tao node moi). Moi node tu quay 2 co the duyet qua mot phan hoac toan bo quay 1 nen so node di qua la O(n * m) (voi n, m la so khach cua hai quay).
- So do con tro tren vi du mau:
  Quay 1: 101 -> 104 -> 105 -> 109 -> None (tail = 109)
  Quay 2: 103 -> 106 -> ... -> None
  Lay node 103 tu lane2: duyet lane1 thay 101 < 103 < 104 -> noi 101 -> 103 -> 104.
- Ma gia:
  HAM merge_v1(lane1, lane2):
      moved <- lane2.size
      NEU lane2.head == None: TRA VE 0
      curr2 <- lane2.head
      KHI curr2 != None:
          next2 <- curr2.next
          curr2.next <- None
          chen_tang_dan(lane1, curr2)
          curr2 <- next2
      lane2.head <- None; lane2.tail <- None; lane2.size <- 0
      TRA VE moved

Giai phap 2 (merge_v2 - Tron hai danh sach tang dan bang dummy va hai con tro):
- Y tuong: Dung hai con tro p1 (tren lane1) va p2 (tren lane2) cung node gia dummy va con tro last de noi lan luot node co gia tri nho hon trong mot luot duyet duy nhat, sau do noi phan con lai vao last va cap nhat head, tail, size cho lane1, lam rong lane2. So node di qua la O(n + m).
- So do con tro tren vi du mau:
  dummy -> last
  So sanh p1 (101) va p2 (103): chon 101, last.next = 101, dời last va p1 -> 104; tiep tuc chon 103 tu p2, last.next = 103, dời last va p2 -> 106... Cuoi cung noi phan du va gan lane1.tail.
- Ma gia:
  HAM merge_v2(lane1, lane2):
      moved <- lane2.size
      NEU lane2.head == None: TRA VE 0
      NEU lane1.head == None:
          lane1.head <- lane2.head; lane1.tail <- lane2.tail; lane1.size <- lane2.size
          lane2.head <- None; lane2.tail <- None; lane2.size <- 0
          TRA VE moved
      dummy <- Node(0); last <- dummy; p1 <- lane1.head; p2 <- lane2.head
      KHI p1 != None VA p2 != None:
          NEU p1.value <= p2.value:
              last.next <- p1; p1 <- p1.next
          NGUOC LAI:
              last.next <- p2; p2 <- p2.next
          last <- last.next
      NEU p1 != None: last.next <- p1
      NGUOC LAI: last.next <- p2
      lane1.head <- dummy.next
      KHI last.next != None: last <- last.next
      lane1.tail <- last
      lane1.size <- lane1.size + moved
      lane2.head <- None; lane2.tail <- None; lane2.size <- 0
      TRA VE moved


3. SO SANH VA CHON GIAI PHAP

- Toc do (so node di qua / thoi gian):
  + Giai phap 1: O(n * m) — khi n gap doi, thoi gian tang khoang ~4 lan (tham khao de: 14.55 -> 59.26 -> 227.92 ms).
  + Giai phap 2: O(n + m) — khi n gap doi, thoi gian tang khoang ~2 lan (tham khao de: 0.08 -> 0.17 -> 0.33 ms; 100.000 khach moi quay chay duoi 1 giay).
- Bo nho phu:
  + Giai phap 1: O(1) (chi dung bien con tro tam, khong tao node moi, khong dung list).
  + Giai phap 2: O(1) (chi dung them 1 node dummy va vai con tro).
- De doc:
  + Giai phap 1: rat de hinh dung theo thao tac chen tung khach vao dung vi tri.
  + Giai phap 2: ro rang, gon theo mau tron hai danh sach lien ket da sap xep.
- De bao tri:
  + Giai phap 1: can chu y cac truong hop bien khi chen dau, chen giua, noi cuoi va cap nhat tail.
  + Giai phap 2: tap trung cap nhat head, tail va lam rong lane2 o mot noi, it nhanh bien bi cat vun.
- Phu hop boi canh:
  + Giai phap 1: phu hop khi quy mo nho hoac kiem thu logic tung buoc.
  + Giai phap 2: phu hop voi thuc te dong khach va bai kiem tra tai lon (hang nghin den 100.000 khach).

Giai phap duoc chon va ly do:
Chon Giai phap 2 (merge_v2) vi giu nguyen node, bo nho phu O(1) nhu Giai phap 1 nhung giam do phuc tap tu O(n * m) xuong O(n + m), dap ung yeu cau gop hai quay 100.000 khach trong duoi 1 giay va on dinh khi dong khach.