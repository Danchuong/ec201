# Ke hoach demo WFMS/BPMS

Muc tieu demo: chung minh quy trinh ban thuoc OTC da kenh co the duoc quan ly bang workflow co trang thai, nguoi phu trach, rule tu dong va xu ly ngoai le.

## 1. So sanh cong cu

| Cong cu | Diem manh | Diem yeu | Vai tro trong bai |
|---|---|---|---|
| Trello | Lap board nhanh, de chup hinh, label/list/card truc quan, co Butler automation | Khong phai BPMS chuan BPMN/DMN | Demo chinh |
| Base.vn Workflow | Giao dien doanh nghiep, co stage/custom field/report | Phu thuoc tai khoan va quyen truy cap | Du phong neu co account |
| Camunda | Dung BPMN/DMN, dung tinh than BPMS | Setup ton thoi gian, rui ro ky thuat cao hon | Demo nang cao/de xuat ky thuat |

Khuyen nghi: dung Trello lam demo chinh de chac chan co san pham trinh bay; dung Camunda lam phan nang cao neu con thoi gian.

## 2. Trello board

Ten board: `Xu ly don thuoc O2O - FPT Long Chau`

### 2.1. Cac cot trang thai

1. `Moi tiep nhan`
2. `Cho kiem tra toa`
3. `Cho tu van duoc si`
4. `Cho xac nhan ton kho`
5. `Cho thanh toan`
6. `Dang soan hang`
7. `Dang giao / Cho nhan tai nha thuoc`
8. `Hoan tat`
9. `Ngoai le / Khieu nai`

### 2.2. Labels

- `Co toa`
- `Khong toa`
- `Can tu van`
- `Thuoc ke don`
- `Thieu ton kho`
- `Giao O2O`
- `Nhan tai nha thuoc`
- `Uu tien`

### 2.3. Custom fields nen co

- `Prescription`: Yes/No.
- `Order type`: OTC/Rx/Mixed.
- `Fulfillment`: Delivery/Pickup.
- `Stock status`: In stock/Partial/Out of stock.
- `Payment`: COD/Paid/Failed.
- `Assigned store`: ten nha thuoc xu ly.
- `Customer phone`: so dien thoai.

### 2.4. Checklist trong card

Checklist `Kiem tra don`:

- Kiem tra thong tin khach hang.
- Kiem tra loai thuoc.
- Kiem tra toa neu co.
- Kiem tra ton kho.
- Xac nhan thanh toan.
- Soan hang va kiem tra han dung.
- Ban giao giao hang/nhan tai nha thuoc.

Checklist `Xu ly ngoai le`:

- Ghi nhan ly do ngoai le.
- Lien he khach hang.
- De xuat thay the/chuyen cua hang.
- Cap nhat ket qua xu ly.
- Dong ticket.

## 3. Trello automation rules

1. Khi card moi co `Prescription = Yes`, gan label `Co toa` va chuyen sang `Cho kiem tra toa`.
2. Khi gan label `Khong toa` va khong co `Can tu van`, chuyen sang `Cho xac nhan ton kho`.
3. Khi gan label `Can tu van`, chuyen sang `Cho tu van duoc si` va assign duoc si.
4. Khi `Stock status = Out of stock`, gan label `Thieu ton kho`, chuyen sang `Ngoai le / Khieu nai`, tao checklist `Xu ly ngoai le`.
5. Khi `Payment = Paid`, chuyen card sang `Dang soan hang`.
6. Khi card vao `Dang giao / Cho nhan tai nha thuoc`, set due date trong ngay.
7. Neu card qua due date o buoc giao, them comment `Giao that bai lan 1`, chuyen sang `Ngoai le / Khieu nai`, assign CSKH.
8. Tao card button `Hoan tat don`: set payment/delivery done, chuyen sang `Hoan tat`, dong checklist.

## 4. Du lieu mau de demo

| Ma don | Tinh huong | Labels | Luong xu ly |
|---|---|---|---|
| LC-001 | Mua Paracetamol, khong toa, du ton, giao O2O | `Khong toa`, `Giao O2O` | Moi tiep nhan -> Ton kho -> Thanh toan -> Soan hang -> Giao -> Hoan tat |
| LC-002 | Don co toa ro, can duoc si xac nhan, nhan tai nha thuoc | `Co toa`, `Thuoc ke don`, `Nhan tai nha thuoc` | Moi tiep nhan -> Kiem tra toa -> Tu van -> Ton kho -> Thanh toan -> Soan hang -> Cho nhan -> Hoan tat |
| LC-003 | Co toa nhung anh mo, thieu thong tin | `Co toa`, `Can tu van` | Moi tiep nhan -> Kiem tra toa -> Ngoai le, yeu cau bo sung |
| LC-004 | Vitamin OTC nhung cua hang gan nhat het hang | `Khong toa`, `Thieu ton kho`, `Giao O2O` | Moi tiep nhan -> Ton kho -> Ngoai le -> Chuyen cua hang -> Thanh toan -> Tiep tuc |
| LC-005 | Don dang giao nhung khach khong nghe may | `Giao O2O` | Dang giao -> Ngoai le/Khieu nai -> CSKH goi lai -> Giao lai hoac huy |

## 5. Anh nen chup dua vao slide

1. Toan canh board co 9 cot.
2. Chi tiet card `LC-002`, hien label, custom field va checklist.
3. Mot rule automation: `Co toa -> Cho kiem tra toa`.
4. Case ngoai le `LC-004` hoac `LC-005`.
5. Neu lam Camunda: anh BPMN tong the va DMN decision table.

## 6. Phuong an Camunda nang cao

BPMN chinh: `Order-to-Delivery for OTC O2O`

Lanes:

- Khach hang.
- App/Web.
- Duoc si.
- Cua hang/Kho.
- Cong thanh toan.
- Giao van.
- CSKH.

Workflow states:

1. Receive order.
2. Review prescription.
3. Consult pharmacist.
4. Check stock and route store.
5. Confirm payment.
6. Pick and verify medicine.
7. Deliver/Pickup.
8. Close case or open complaint.

DMN: `Phan loai don hang`

Input:

- `hasPrescription`
- `isPrescriptionDrug`
- `needsConsultation`
- `stockStatus`
- `fulfillmentType`

Output:

- `nextTask`
- `priority`
- `exceptionFlag`

Rules mau:

| hasPrescription | isPrescriptionDrug | needsConsultation | stockStatus | fulfillmentType | nextTask | priority | exceptionFlag |
|---|---|---|---|---|---|---|---|
| no | no | no | in_stock | delivery | Check stock / Payment | normal | false |
| yes | yes | any | in_stock | pickup | Review prescription | high | false |
| any | any | yes | in_stock | any | Consult pharmacist | high | false |
| any | any | any | out_of_stock | any | Exception handling | high | true |
| no | no | no | in_stock | pickup | Pickup ready | normal | false |

## 7. Thong diep khi thuyet trinh demo

Demo chinh bang Trello cho thay workflow van hanh thuc te: trang thai, actor, handoff va ngoai le.

Demo nang cao bang Camunda cho thay kha nang chuan hoa BPMN/DMN: tach luong quy trinh khoi bang quyet dinh nghiep vu.

