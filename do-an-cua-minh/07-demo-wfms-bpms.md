# Ke hoach demo WFMS/BPMS bang Camunda

Muc tieu demo: chung minh quy trinh ban thuoc OTC da kenh, giao hang O2O va xu ly sau ban co the duoc mo phong tren BPMS bang BPMN, DMN, task form, process variables va nhanh ngoai le.

Quyet dinh cap nhat: **Camunda la demo chinh bat buoc**. Trello/Base chi dung lam minh hoa phu neu can giai thich workflow board, khong thay the phan Camunda.

## 1. Cong cu va vai tro trong bai

| Cong cu | Diem manh | Diem yeu | Vai tro trong bai |
|---|---|---|---|
| Camunda | Ho tro BPMN/DMN, process instance, task form, process variables, audit trail | Can setup va can file model dung chuan | Demo chinh |
| Trello | De chup board trang thai, de thuyet minh handoff cho nguoi khong quen BPMS | Khong phai BPMS chuan BPMN/DMN, khong co token flow/decision table | Minh hoa phu neu can |
| Base.vn Workflow | Gan voi workflow doanh nghiep, co stage/custom field | Phu thuoc tai khoan va quyen truy cap | Du phong neu co account |

Thong diep chinh khi thuyet trinh: Trello chi cho thay board trang thai; Camunda cho thay business process co the thuc thi/mo phong bang BPMN va rule tu dong bang DMN.

## 2. Artifact Camunda da tao

Thu muc: `do-an-cua-minh/camunda/`

| File | Vai tro |
|---|---|
| `long-chau-otc-o2o-process.bpmn` | BPMN executable process mo phong luong Order-to-Delivery for OTC O2O |
| `phan-loai-don-hang.dmn` | DMN decision table phan loai don OTC/Rx/ngoai le |
| `demo-data.json` | Du lieu mau cho cac case chay thu |
| `README.md` | Huong dan import/deploy/chup hinh minh chung |

## 3. BPMN chinh

Ten process: `LongChau_OTC_O2O_Order_Process`

Lane noi bo:

- `Kenh so / OMS`.
- `Duoc si`.
- `Nha thuoc / Kho`.
- `Cong thanh toan`.
- `Giao van / CSKH`.

Task chinh:

1. `Tiep nhan yeu cau mua thuoc`.
2. `DMN phan loai OTC/Rx`.
3. `Duoc si kiem tra toa`.
4. `Tu van duoc si`.
5. `Kiem tra ton kho va chon diem xu ly`.
6. `Xac nhan thanh toan`.
7. `Soan hang va kiem tra thuoc`.
8. `Tao ma van don va thong bao tracking`.
9. `Giao hang tan noi` hoac `Hoan tat nhan tai nha thuoc`.
10. `Gui huong dan sau ban va moi danh gia`.
11. `Mo ticket CSKH / xu ly ngoai le`.

Gateway chinh:

- `Buoc tiep theo?` sau DMN phan loai.
- `Toa hop le?`.
- `Ket qua tu van?`.
- `Du ton/SLA?`.
- `Thanh toan hop le?`.
- `Giao hang hay pickup?`.
- `Giao thanh cong?`.
- `Nhan thanh cong?`.

## 4. DMN chinh

Ten decision: `Decision_Classify_OTC_Order`

Input:

- `hasPrescription`: khach co tai toa hay khong.
- `isPrescriptionDrug`: gio hang co SKU nghi Rx hay khong.
- `needsConsultation`: co dau hieu can duoc si tu van hay khong.
- `stockStatus`: `in_stock`, `partial`, `out_of_stock`.
- `fulfillmentType`: `delivery` hoac `pickup`.

Output:

- `nextTask`: `CHECK_STOCK`, `REVIEW_PRESCRIPTION`, `CONSULT_PHARMACIST`, `EXCEPTION`.
- `priority`: `normal` hoac `high`.
- `exceptionFlag`: true/false.
- `note`: ly do rule duoc ap dung.

Rules mau:

| Dieu kien | nextTask | priority | exceptionFlag | Y nghia |
|---|---|---|---|---|
| `stockStatus = out_of_stock` | `EXCEPTION` | `high` | true | Khong co diem xu ly du ton |
| `stockStatus = partial` | `EXCEPTION` | `high` | true | Thieu mot phan hang |
| `isPrescriptionDrug = true` | `REVIEW_PRESCRIPTION` | `high` | false | Co SKU can duoc si kiem tra |
| `hasPrescription = true` | `REVIEW_PRESCRIPTION` | `high` | false | Khach co toa |
| `needsConsultation = true` | `CONSULT_PHARMACIST` | `high` | false | Khach can tu van |
| OTC thuan, du ton | `CHECK_STOCK` | `normal` | false | Di tiep sang ton kho/thanh toan |

## 5. Form trong Camunda

Generated task forms nam truc tiep trong BPMN:

| Task | Form fields |
|---|---|
| `Task_CaptureOrder` | `orderCode`, `hasPrescription`, `isPrescriptionDrug`, `needsConsultation`, `stockStatus`, `fulfillmentType` |
| `Task_ReviewPrescription` | `prescriptionApproved`, `prescriptionNote` |
| `Task_ConsultPharmacist` | `consultResult`, `consultNote` |
| `Task_CheckStock` | `stockStatus`, `assignedStore` |
| `Task_ConfirmPayment` | `paymentMethod`, `paymentStatus` |
| `Task_PickVerifyMedicine` | `barcodeMatched`, `lotExpiryOk`, `pharmacistFinalCheck` |
| `Task_DeliverOrder` | `deliveryResult`, `podCode` |
| `Task_CompletePickup` | `pickupResult`, `pickupOtp` |
| `Task_OpenAfterSalesTicket` | `ticketType`, `ticketNote` |

## 6. Demo data

| Ma case | Tinh huong | Duong chay ky vong |
|---|---|---|
| `LC-001` | OTC thuan, giao tan noi, COD, giao thanh cong | Tiep nhan -> DMN -> Ton kho -> Thanh toan -> Soan hang -> Giao -> Hoan tat |
| `LC-002` | Co toa/Rx, duoc si duyet, pickup tai nha thuoc | Tiep nhan -> DMN -> Kiem tra toa -> Tu van -> Ton kho -> Thanh toan -> Soan hang -> Pickup -> Hoan tat |
| `LC-003` | Co toa nhung anh mo/thieu thong tin | Tiep nhan -> DMN -> Kiem tra toa -> Yeu cau bo sung -> Dung xu ly |
| `LC-004` | OTC thuan nhung nha thuoc gan nhat thieu ton | Tiep nhan -> DMN -> Ton kho -> Mo ticket dieu phoi/chuyen cua hang |
| `LC-005` | Dang giao nhung khach tu choi nhan | Tiep nhan -> DMN -> Giao hang -> Mo ticket CSKH |

Khi thuyet trinh, chay toi thieu 3 case:

1. `LC-001` de chung minh happy path.
2. `LC-004` de chung minh ngoai le ton kho/routing.
3. `LC-005` de chung minh ngoai le giao hang va sau ban.

## 7. Anh can chup dua vao slide/report

1. BPMN tong the trong Camunda Modeler.
2. DMN decision table `Decision_Classify_OTC_Order`.
3. Form task `Tiep nhan yeu cau mua thuoc`.
4. Form task `Duoc si kiem tra toa` hoac `Kiem tra ton kho`.
5. Process instance `LC-001` ket thuc thanh cong.
6. Process instance `LC-004` hoac `LC-005` ket thuc o nhanh ngoai le.
7. Task list hoac history de thay audit trail.

## 8. Cach trinh bay ngan gon trong slide

Slide 1: Tai sao dung Camunda.

- Camunda la BPMS chuan BPMN/DMN.
- Phu hop voi yeu cau co pool/lane, gateway, data object va automation.
- Trello chi la board trang thai, khong du de chung minh BPMS.

Slide 2: BPMN end-to-end.

- Chi ra 5 lane.
- Highlight DMN task, ton kho, thanh toan, giao hang, ticket sau ban.

Slide 3: DMN phan loai don.

- Input: toa, Rx, can tu van, ton kho, hinh thuc nhan.
- Output: nextTask, priority, exceptionFlag.

Slide 4: Demo cases.

- `LC-001`: happy path.
- `LC-004`: thieu ton.
- `LC-005`: giao that bai/ticket sau ban.

## 9. Rủi ro neu chi dung Trello

- Khong chung minh duoc BPMS/BPMN/DMN.
- Khong co token flow, process variables, business rule task hay decision table.
- Khong the hien ro audit trail va user task history.
- Cac automation point trong Chuong 7 se bi nhin nhu rule board don gian, khong phai mo phong quy trinh co the thuc thi.

Ket luan: de nop bai an toan, Camunda phai la demo chinh; Trello/Base chi nen la phan bo sung neu can hinh anh truc quan.
