# Ke hoach lam do an EC201 cua minh

Muc tieu: dung quy trinh lam viec cua nhom ban lam mau phuong phap, nhung xay dung mot de tai moi va noi dung moi.

## 1. Huong de tai nen chon

De tai da chot tam thoi:

**Phan tich va thiet ke quy trinh nghiep vu ban thuoc OTC da kenh, giao hang O2O va xu ly dich vu sau ban tai FPT Long Chau.**

Ly do:

- Khac hoan toan voi Techcombank, giam rui ro trung lap.
- Co nhieu quy trinh nghiep vu ro: dat hang OTC, phan loai don OTC/Rx, tu van, ton kho, thanh toan, soan hang, giao hang, khieu nai.
- De ve BPMN vi co nhieu lane: khach hang, app/web, duoc si, nha thuoc, kho, cong thanh toan, giao hang, CSKH.
- De trien khai demo bang Trello/Base/Camunda vi workflow co trang thai ro rang.
- Co kha nang tu dong hoa hop ly: OCR toa thuoc, routing don hang, canh bao thieu ton kho, nhac khach hang, ticket khieu nai.

## 2. Cac de tai du phong

1. Bach Hoa Xanh: quy trinh dat hang thuc pham online va giao hang tu cua hang gan nhat.
2. Giao Hang Nhanh/Viettel Post: quy trinh tiep nhan, phan loai, van chuyen va xu ly giao that bai.
3. Highlands/Phuc Long: quy trinh dat mon da kenh, pha che, giao nhan va cham soc khach hang.

De xuat van nen chon Long Chau vi quy trinh vua co ban le, vua co yeu to tu van chuyen mon, nen bai co chieu sau hon. Tiem chung se duoc xem la luong mo rong, khong phai luong chinh, de tranh bai qua rong.

## 3. Cau truc report du kien

1. Chuong 1: Tong quan ve FPT Long Chau.
2. Chuong 2: Ly do chon de tai.
3. Chuong 3: Muc tieu de tai.
4. Chuong 4: Phuong phap nghien cuu.
5. Chuong 5: Co so ly thuyet va nghien cuu lien quan.
6. Chuong 6: Business process landscape cua FPT Long Chau.
7. Chuong 7: Quy trinh nghiep vu ban thuoc OTC da kenh va giao hang O2O.
8. Chuong 8: Ket luan, han che, huong phat trien.

## 4. Business process landscape du kien

### Management processes

- Quan tri chien luoc mo rong chuoi nha thuoc.
- Quan tri chat luong dich vu va tuan thu duoc.
- Quan tri rui ro van hanh va bao mat du lieu khach hang.
- Quan tri tai chinh va hieu qua cua hang.

### Core processes

- Tu van va ban thuoc tai nha thuoc.
- Dat thuoc online va giao hang O2O.
- Kiem tra toa thuoc va tu van duoc si.
- Quan ly tiem chung/dich vu suc khoe neu mo rong.
- Cham soc khach hang va xu ly khieu nai.

### Support processes

- Quan ly ton kho va bo sung hang.
- Quan ly nhan su/dao tao duoc si.
- Quan ly nha cung cap.
- Van hanh he thong app/web/CRM/POS.
- Marketing va chuong trinh thanh vien.

## 5. Core process group se dao sau

Chon nhom: **Ban thuoc OTC da kenh gan voi giao hang O2O va xu ly sau ban.**

Cac quy trinh chi tiet nen ve BPMN:

1. Tiep nhan nhu cau mua thuoc OTC tu app, web hoac hotline.
2. Kiem tra toa thuoc va phan loai don OTC/Rx.
3. Tu van duoc si va xac nhan san pham phu hop.
4. Kiem tra ton kho va chon nha thuoc/kho xu ly.
5. Xac nhan thanh toan va tao don hang.
6. Soan hang, kiem tra thuoc va dong goi.
7. Ban giao giao hang hoac chuan bi nhan tai nha thuoc.
8. Hoan tat giao hang/click-and-collect.
9. Xu ly doi tra, khieu nai hoac tu van sau ban.
10. Dat lich tiem chung va tiep nhan tiem tai diem dich vu, neu can luong mo rong.

## 6. Demo workflow de lam

Neu can nhanh va chac:

- Dung Trello hoac Base.vn.
- Tao board "Xu ly don thuoc O2O".
- Cac cot: Moi tiep nhan, Cho kiem tra toa, Cho tu van, Cho ton kho, Cho thanh toan, Dang soan hang, Dang giao, Hoan tat, Khieu nai.
- Moi card la mot don hang.
- Gan label: Co toa, Khong toa, Can tu van, Thieu ton kho, Uu tien.
- Automation don gian:
  - don co toa -> chuyen sang "Cho kiem tra toa";
  - don thieu ton kho -> tao task bo sung hang;
  - don giao that bai -> tao ticket CSKH.

Neu muon diem ky thuat cao hon:

- Dung Camunda.
- Ve BPMN cho mot quy trinh chinh.
- Them DMN cho bang quyet dinh "phan loai don hang":
  - co toa/khong toa;
  - thuoc ke don/khong ke don;
  - con ton/thieu ton;
  - giao hang/nhan tai nha thuoc.

## 7. Viec can lam ngay tiep theo

1. Chot de tai.
2. Lap danh sach nguon du lieu can tim.
3. Tao outline report chi tiet.
4. Tao danh sach BPMN can ve.
5. Chon cong cu demo workflow.
6. Bat dau viet chuong 1 va chuong 2.
