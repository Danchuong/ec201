# Process specs de ve BPMN

Core process group: **Ban thuoc OTC da kenh gan voi giao hang O2O va xu ly sau ban.**

Moi quy trinh duoi day co the chuyen thanh mot BPMN rieng. Khi ve, can co pool/lane, data object, gateway va text annotation.

## 1. Tiep nhan nhu cau mua thuoc OTC da kenh

Muc tieu: ghi nhan nhu cau mua thuoc tu app, web hoac hotline va tao yeu cau xu ly chuan hoa.

Pool/lane:

- Khach hang.
- Kenh so/Call center.
- OMS Long Chau.

Data objects:

- Ho so khach hang.
- Gio thuoc OTC.
- Dia chi giao hang.
- Lich su mua.
- Consent lien he.

Gateway chinh:

- Khach tu dat hay can hotline ho tro?
- Thong tin dat hang da du chua?

Automation point:

- Tu dong dien thong tin thanh vien.
- Validate dia chi va so dien thoai.
- Tao ma yeu cau.
- Day ticket vao trang thai `Moi tiep nhan`.

Dau ra: yeu cau mua thuoc hop le kem ma phien xu ly.

Text annotation nen co: "Thuoc ke don khong ban truc tuyen; neu don co dau hieu Rx, chuyen sang buoc kiem tra toa/tu van."

## 2. Kiem tra toa thuoc va phan loai don OTC/Rx

Muc tieu: xac dinh don chi gom OTC hay co thuoc ke don/anh toa can duoc si kiem tra.

Pool/lane:

- OMS.
- Duoc si kiem duyet.
- Khach hang.

Data objects:

- Anh toa.
- Danh muc SKU.
- Rule phan loai thuoc.
- Checklist tuan thu.

Gateway chinh:

- Co toa hay khong?
- Don la OTC hoan toan hay co Rx?
- Anh toa ro hay mo/thieu thong tin?

Automation point:

- OCR anh toa.
- Rule engine phan loai OTC/Rx.
- Flag don can duoc si xem thu cong.

Dau ra: trang thai `OTC thuan`, `Can duoc si`, hoac `Yeu cau bo sung/Tu choi`.

Text annotation nen co: "Quy trinh can luu vet ly do phan loai de phuc vu tuan thu va CSKH."

## 3. Tu van duoc si va xac nhan san pham phu hop

Muc tieu: bao dam khach hang duoc tu van dung san pham, cach dung co ban va phuong an thay the neu can.

Pool/lane:

- Khach hang.
- Duoc si tu van.
- CRM/Chat/Call.

Data objects:

- Phieu tu van.
- Trieu chung khach khai bao.
- Danh sach san pham thay the.
- Canh bao chong chi dinh co ban.
- Transcript tu van.

Gateway chinh:

- Khach chap nhan san pham goc hay thay the?
- Co dau hieu can khuyen nghi di kham khong?

Automation point:

- Goi y kich ban tu van.
- Mẫu hội thoại chat/call.
- Nhac disclaimer.
- Luu transcript vao CRM.

Dau ra: danh muc san pham da duoc khach xac nhan hoac ket qua dung ban va huong dan tiep theo.

Text annotation nen co: "Tu van khong thay the chan doan y khoa; truong hop rui ro can khuyen nghi khach den co so y te."

## 4. Kiem tra ton kho va chon diem xu ly don

Muc tieu: chon nha thuoc/kho phu hop de hoan tat don dung SLA va toi uu khoang cach.

Pool/lane:

- OMS.
- Nha thuoc gan khach.
- Kho/Hub.
- Duoc si cua hang.

Data objects:

- Ton kho real-time.
- Lo/hang va han dung.
- Vi tri cua hang.
- SLA giao hang.
- Danh sach don uu tien.

Gateway chinh:

- Cua hang gan nhat co du hang khong?
- Co can tach don/chuyen kho khong?
- Don giao hang hay nhan tai nha thuoc?

Automation point:

- Routing engine.
- Giu ton tam thoi.
- Canh bao thieu ton.
- Tao task bo sung hang/chuyen cua hang.

Dau ra: diem xu ly duoc chot va ton kho duoc giu cho don.

Text annotation nen co: "Neu hang tam het, thoi gian giao co the keo dai; can thong bao lai cho khach hang."

## 5. Xac nhan thanh toan va tao don hang

Muc tieu: chot phuong thuc thanh toan, tao sales order va sinh ma van don noi bo.

Pool/lane:

- Khach hang.
- Cong thanh toan/COD.
- OMS/POS.

Data objects:

- Don hang.
- Gia ban.
- Phi giao hang.
- Khuyen mai/diem thanh vien.
- Bien nhan thanh toan.

Gateway chinh:

- Thanh toan online thanh cong hay that bai?
- COD hay tra truoc?
- Don co can xac minh them khong?

Automation point:

- Tinh voucher/diem.
- Goi payment gateway.
- Retry thanh toan.
- Tu dong chuyen trang thai sang `Dang soan hang` khi da thanh toan.

Dau ra: don hang da xac nhan hoac don bi treo/huy.

Text annotation nen co: "Long Chau ho tro COD, vi dien tu, the ngan hang va QR chuyen khoan."

## 6. Soan hang, kiem tra thuoc va dong goi

Muc tieu: lay dung SKU, dung so luong, dung han dung va dong goi truoc khi ban giao.

Pool/lane:

- Nhan vien nha thuoc/kho.
- Duoc si kiem tra cuoi.
- POS/OMS.

Data objects:

- Pick list.
- Phieu kiem thuoc.
- Batch/lot.
- Han dung.
- Tem don hang.
- Huong dan su dung.

Gateway chinh:

- Soan du hang hay thieu?
- Kiem tra chat luong dat hay phai thay batch/SKU?

Automation point:

- Quet barcode.
- Doi chieu lot-expiry.
- In tem.
- Checklist dien tu bat buoc truoc khi dong goi.

Dau ra: kien hang dat chuan san sang giao hoac phieu ngoai le de xu ly lai.

Text annotation nen co: "Hang da cat lieu, hang lanh, hang tiem chich co the co dieu kien doi tra rieng."

## 7. Ban giao giao hang hoac chuan bi nhan tai nha thuoc

Muc tieu: chuyen quyen xu ly cuoi sang don vi giao nhan hoac quay pick-up co kiem soat.

Pool/lane:

- Nha thuoc/kho.
- Don vi giao hang.
- Khach hang.

Data objects:

- Manifest ban giao.
- Ma van don.
- OTP nhan hang.
- Thoi gian hen.

Gateway chinh:

- Giao tan noi hay khach tu nhan?
- Shipper da nhan don dung han chua?

Automation point:

- Goi API hang van chuyen.
- Gui OTP/push notification.
- Cap nhat tracking tu dong.

Dau ra: don o trang thai `Dang giao` hoac `San sang nhan tai nha thuoc`.

Text annotation nen co: "Khach co the hen gio giao tu 8h den 20h theo chinh sach giao hang."

## 8. Hoan tat giao hang/click-and-collect va xac nhan sau ban

Muc tieu: xac nhan giao thanh cong, thu COD neu co va dong vong don hang.

Pool/lane:

- Shipper/Quay nhan.
- Khach hang.
- OMS/CRM.

Data objects:

- Bang chung giao hang.
- OTP/POD.
- Bien nhan COD.
- Thoi diem hoan tat.

Gateway chinh:

- Giao thanh cong?
- Khach vang mat?
- Khach tu choi nhan?
- Qua thoi gian giu don?

Automation point:

- ePOD.
- Auto-close don.
- Kich hoat tin nhan huong dan su dung/danh gia dich vu.

Dau ra: don hoan tat, don giao that bai hoac don hoan ve.

Text annotation nen co: "Neu giao lan dau khong thanh cong, can lien he khach hang de sap xep lai lich giao."

## 9. Xu ly doi tra, khieu nai va tu van sau ban

Muc tieu: tiep nhan su co sau mua va xu ly theo chinh sach dich vu, chat luong san pham hoac giao van.

Pool/lane:

- Khach hang.
- CSKH.
- Duoc si.
- Nha thuoc.
- Doi tac giao hang.

Data objects:

- Ticket khieu nai.
- Anh san pham.
- Hoa don.
- Chinh sach doi tra.
- Bien ban xu ly.

Gateway chinh:

- Khieu nai thuoc chat luong san pham, tu van su dung hay loi giao van?
- Du dieu kien doi tra/hoan tien khong?
- Can escalate den quan ly/chat luong khong?

Automation point:

- Auto-create ticket khi giao that bai hoac danh gia xau.
- SLA timer.
- Rule dinh tuyen ticket theo loai su co.

Dau ra: ticket dong voi ket qua hoan tien, doi hang, tu van xong hoac escalate.

Text annotation nen co: "Chinh sach doi tra thuong co gioi han 30 ngay va loai tru mot so nhom san pham."

## 10. Luong mo rong: Dat lich tiem chung va tiep nhan tiem

Muc tieu: mo rong sang dich vu suc khoe tu dat lich den hoan tat mui tiem va nhac lich mui sau.

Pool/lane:

- Khach hang.
- App/Web/CRM.
- Diem tiem.
- Dieu duong/Bac si.
- Thu ngan.

Data objects:

- Ho so nguoi tiem.
- Lich hen.
- Phieu sang loc.
- Phieu dong y tiem.
- Ho so mui tiem.
- Lich nhac mui sau.

Gateway chinh:

- Con slot hay khong?
- Khach du dieu kien sang loc hay phai hoan/chuyen kham?
- Thanh toan truoc hay tai quay?

Automation point:

- Booking slot.
- Nhac lich tu dong.
- QR check-in.
- Cap nhat ho so tiem va nhac mui ke tiep.

Dau ra: lich hen da xac nhan, ca tiem hoan tat co ho so cap nhat, hoac ca bi hoan/huy.

Text annotation nen co: "Luong tiem chung la phan mo rong; chi dua vao report neu con thoi gian sau khi hoan tat luong ban thuoc O2O."
