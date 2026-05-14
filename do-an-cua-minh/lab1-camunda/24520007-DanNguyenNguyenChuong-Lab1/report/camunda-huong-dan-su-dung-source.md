# Huong dan su dung Camunda Lab 1

Tai lieu nay duoc tao tu mot luong chay that tren local Docker de ban hoc nhanh cach thao tac Camunda Tasklist voi quy trinh `Xu ly don thuoc OTC da kenh`.

## 1. Chuan bi

Chay Docker:

```bash
cd /Users/mrchuongdan/Documents/GitHub/ec201/do-an-cua-minh/lab1-camunda/24520007-DanNguyenNguyenChuong-Lab1/docker
docker compose up -d --build
```

Mo Tasklist:

```text
http://127.0.0.1:18080/camunda/
```

Tai khoan dang nhap:

```text
demo / demo
```

Neu muon xem BOT dang xu ly:

```bash
docker compose logs -f workers
```

## 2. Dang nhap

Mo trang login Camunda va nhap tai khoan `demo / demo`.

![Trang dang nhap](media/step-01-login-page.png){ width=90% }

![Da nhap tai khoan](media/step-02-login-filled.png){ width=90% }

## 3. Tasklist sach

Sau khi don du lieu mau, Tasklist chi con dung giao dien can thiet. Day la trang nen de ban bat dau.

![Tasklist sau khi don sach](media/step-03-tasklist-clean.png){ width=90% }

## 4. Start process

Trong thanh ben trai, bam `Start process`, tim `Xu ly don thuoc OTC da kenh`, roi bam `Start`.

![Hop thoai Start process](media/step-04-start-process-dialog.png){ width=90% }

![Da chon process Long Chau OTC](media/step-05-start-selected.png){ width=90% }

## 5. User Task 1 - Tiep nhan don OTC

Sau khi start process, Tasklist se tao task dau tien `Tiep nhan don OTC`.

![Task dau tien da duoc tao](media/step-06-task-created.png){ width=90% }

Mo task do, bam `Claim`, roi dien form:

- `Ma don hang`: `HD-001`
- `Ten khach hang`: `Nguyen Van A`
- `So dien thoai`: `0900000000`
- `Email khach hang`: `vana@example.com`
- Tick `Can duoc si tu van`
- `Hinh thuc nhan hang`: `Giao tan noi`
- `Muc uu tien don OTC`: `Uu tien gap`
- `Tinh huong ton kho mo phong`: `Du hang tai cua hang`
- `Ghi chu san pham OTC`: ghi chu tu do

![Form tiep nhan don OTC](media/step-07-order-form.png){ width=90% }

![Form tiep nhan da dien](media/step-08-order-form-filled.png){ width=90% }

Luu y:

- Tren ban `camunda/camunda-bpm-platform:run-latest`, Tasklist co luc hien banner `The task has been removed.` sau khi di qua nhieu task cu.
- Neu gap banner nay, cach nhanh nhat la `F5`, mo tab Tasklist moi, hoac login lai.
- Khi muon `Complete`, nen `Claim` task truoc.

## 6. User Task 2 - Tu van va xac nhan don OTC

Sau khi task 1 xong, quy trinh se sang task cua duoc si.

![Task duoc si xuat hien](media/step-09-pharmacist-task.png){ width=90% }

Form nay can 3 y chinh:

- Tick `Duoc si dong y tiep tuc don`
- `Ket qua tu van`: chon `San pham phu hop`
- `Ghi chu duoc si`: ghi chu xac nhan

![Form duoc si](media/step-10-pharmacist-form.png){ width=90% }

## 7. BOT tu dong chay

Sau khi duoc si dong y, chuoi Service Task duoi day duoc BOT trong Docker xu ly tu dong:

- `check-stock`
- `reserve-stock`
- `plan-fulfillment`
- `create-delivery`
- `send-notification`

Neu can xac nhan, mo terminal:

```bash
docker compose logs -f workers
```

Neu muon xem email ma BOT gui ra, mo Mailpit inbox:

```text
http://127.0.0.1:18025/
```

Trong log se thay cac dong tuong tu:

```text
[BOT check-stock] orderId=HD-001 stockStatus=in_stock
[BOT reserve-stock] orderId=HD-001 allocationStatus=reserved_local warehouse=STORE-HCM-01
[BOT plan-fulfillment] orderId=HD-001 serviceLevel=same_day provider=GrabExpress OTC
[BOT create-delivery] orderId=HD-001 fulfillmentType=delivery
[BOT send-notification] orderId=HD-001 scenario=delivery_created channel=email recipient=vana@example.com
```

## 8. User Task 3 - Xac nhan ket qua giao nhan

Sau khi BOT tao giao hang, Tasklist se xuat hien task `Xac nhan ket qua giao nhan`.

![Task xac nhan giao hang](media/step-11-delivery-task.png){ width=90% }

Form cuoi cung:

- `Ket qua giao/nhan hang`: chon `Thanh cong` neu muon demo happy path
- `Ma OTP/POD`: nhap ma bat ky, vi du `OTP-1234`
- `Ghi chu giao hang`: ghi chu xac nhan

![Form xac nhan giao hang](media/step-12-delivery-form.png){ width=90% }

## 9. Trang thai hoan tat

Sau khi complete task cuoi, Tasklist tro ve `All tasks (0)`. Day la dau hieu luong happy path da chay xong.

![Tasklist sau khi quy trinh hoan tat](media/step-13-tasklist-complete.png){ width=90% }

Trong history cua engine, instance mau da ket thuc voi `state = COMPLETED`.

## 10. Cach hoc nhanh nhat

De tu luyen lai cho quen tay, ban nen lam lai theo dung thu tu nay:

1. `docker compose up -d --build`
2. Mo `http://127.0.0.1:18080/camunda/`
3. Login `demo / demo`
4. `Start process`
5. `Claim` va `Complete` task 1
6. `Claim` va `Complete` task 2
7. Theo doi BOT tu dong xu ly 2 service task
8. `Claim` va `Complete` task 3
9. Xac nhan Tasklist ve `0 task`

## 11. Ghi chu quan trong

- Tasklist cua image local nay thinh thoang bi loi state giao dien. Logic quy trinh va REST engine van chay dung.
- Neu thay 6 task la cua `invoice`/`ReviewInvoice`, do la du lieu mau cua image Camunda, khong phai bai Lab 1.
- Duong di de demo de nhat la:
  `Can duoc si tu van = co` -> `Duoc si dong y` -> BOT chay -> `Thanh cong`.
- Neu muon demo nhanh nhanh timer va dieu phoi hub, chon `Tinh huong ton kho mo phong = Het hang, can dieu phoi hub`; quy trinh se doi 2 phut roi moi chay tiep.
