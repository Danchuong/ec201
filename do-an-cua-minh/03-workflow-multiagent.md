# Workflow multi-agent cho do an EC201

Muc tieu cua workflow nay la lam bai nhanh nhung khong bi trung viec, khong bi sao chep bai mau Techcombank, va moi dau ra deu co nguoi chiu trach nhiem ro.

## 1. Nguyen tac dieu phoi

- Mot agent chi lam mot nhom viec doc lap.
- Moi agent phai tra ve dau ra co the dua vao report/slide.
- Khong co agent nao duoc sua file tham khao cua nhom ban.
- Moi noi dung tu bai mau chi duoc dung de hoc phuong phap, khong dung lai cau chu, so lieu, hinh ve hay BPMN.
- Rollout chinh giu vai tro tong hop, quyet dinh de tai, chuan hoa report va kiem tra tinh nhat quan.

## 2. Phan vai agent

### Agent A - Mau phuong phap

Nhiem vu:

- Doc `tham-khao-cua-ban/` va `do-an-cua-minh/01-quy-trinh-lam-viec-cua-nhom-ban.md`.
- Rut ra checklist phuong phap cua nhom ban.
- Chi ra phan nao co the tai hien, phan nao khong duoc tai hien.

Dau ra:

- Checklist 10-15 y ve quy trinh lam viec.
- Bang "duoc dung / khong duoc dung".

### Agent B - Nghien cuu de tai va nguon

Nhiem vu:

- Kiem tra cac de tai moi: FPT Long Chau, Bach Hoa Xanh, GHN/Viettel Post.
- Tim nguon du lieu dang tin cay: bao cao thuong nien, website doanh nghiep, trang IR, bai bao tai chinh uy tin.
- Danh gia de tai nao co quy trinh ro nhat de ve BPMN va demo workflow.

Dau ra:

- De tai khuyen nghi so 1.
- Hai de tai du phong.
- Danh sach nguon co URL.
- Cac so lieu co the dua vao chuong "Ly do chon de tai".

### Agent C - Landscape va process architecture

Nhiem vu sau khi chot de tai:

- Xay business process landscape.
- Tach management processes, core processes, support processes.
- Chon core process group de dao sau.

Dau ra:

- Bang landscape 3 lop.
- Ly do chon core process group.
- Danh sach 5-10 quy trinh chi tiet can ve.

### Agent D - BPMN/detail process

Nhiem vu sau khi co core process group:

- Viet dac ta tung quy trinh con.
- Xac dinh pool, lane, data object, gateway, event.
- De xuat noi dung text annotation cho BPMN.

Dau ra:

- 5-10 process specs.
- Moi spec gom: muc tieu, actor, input, output, luong buoc, gateway, data object, automation point.

### Agent E - WFMS/BPMS demo

Nhiem vu:

- De xuat cach demo tren Trello/Base hoac Camunda.
- Neu dung Trello/Base: thiet ke board, cot, label, rule automation.
- Neu dung Camunda: thiet ke BPMN chinh va DMN phan loai.

Dau ra:

- Demo plan co the thuc hien trong 1-2 ngay.
- Anh/chup man hinh hoac mo ta can dua vao slide.

### Agent F - Slide va report editor

Nhiem vu:

- Bien noi dung report thanh slide ngan gon.
- Kiem tra moi slide co dung mot thong diep chinh.
- Kiem tra report khong bi trung lap, khong giong bai Techcombank ve noi dung.

Dau ra:

- Outline slide 20-25 trang.
- Checklist truoc khi nop.

## 3. Thu tu chay agent

1. Chay song song Agent A va Agent B.
2. Rollout chinh tong hop va chot de tai.
3. Chay Agent C de lap landscape.
4. Chay song song Agent D va Agent E.
5. Rollout chinh viet report ban dau.
6. Chay Agent F de bien report thanh slide va review logic.

## 4. Cach quan ly file

- `01-quy-trinh-lam-viec-cua-nhom-ban.md`: chi ghi bai hoc phuong phap.
- `02-ke-hoach-bai-cua-minh.md`: de tai, landscape so bo, core process group.
- `03-workflow-multiagent.md`: quy trinh lam viec voi multi-agent.
- `04-nguon-du-lieu.md`: nguon va so lieu.
- `05-outline-report.md`: muc luc report chi tiet.
- `06-process-specs.md`: dac ta quy trinh de ve BPMN.
- `07-demo-wfms-bpms.md`: ke hoach demo workflow.
- `08-outline-slide.md`: khung slide thuyet trinh.

## 5. Tieu chi hieu qua

- Moi agent co dau ra doc lap, khong lap lai viec cua agent khac.
- Ket qua moi agent phai bien thanh mot file hoac mot phan trong report.
- De tai moi phai co nguon du lieu cong khai.
- It nhat 5 quy trinh chi tiet co du actor, data object va diem quyet dinh.
- Demo workflow phai the hien duoc trang thai, nguoi phu trach, va mot vai diem tu dong hoa.

