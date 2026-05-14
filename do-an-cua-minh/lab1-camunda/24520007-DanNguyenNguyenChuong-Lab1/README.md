# Lab 1 Camunda BPM - 24520007 Dan Nguyen Nguyen Chuong

Thu muc nay gom artifact nop Lab 1 ca nhan cho mon EC201.

## Noi dung can nop

```text
24520007-DanNguyenNguyenChuong-Lab1/
  report/
    24520007-DanNguyenNguyenChuong-Lab1-report-source.md
    24520007-DanNguyenNguyenChuong-Lab1-report.docx
  bpmn/
    long-chau-otc-lab1.bpmn
  forms/
    order-intake.form
    pharmacist-review.form
    delivery-confirmation.form
  src/
    package.json
    workers/
      check-stock-worker.js
      create-delivery-worker.js
      after-sales-worker.js
  docker/
    docker-compose.yml
    README-run.md
  deploy-remote.sh
  video.txt
```

## Cach chay nhanh

1. Chay Camunda Platform 7:

```bash
cd docker
docker compose up -d
```

Neu muon chay BOT bang Docker luon:

```bash
docker compose up -d --build workers
```

2. Truy cap Camunda:

- Local: `http://localhost:18080/camunda/`
- REST API: `http://localhost:18080/engine-rest`
- Mail inbox UI local: `http://localhost:18025/`
- Home server qua Tailscale: `http://100.103.107.56:18080/camunda/`
- REST API home server: `http://100.103.107.56:18080/engine-rest`
- Mail inbox UI home server: `http://100.103.107.56:18025/`

3. Mo Camunda Desktop Modeler va deploy:

- `bpmn/long-chau-otc-lab1.bpmn`
- `forms/order-intake.form`
- `forms/pharmacist-review.form`
- `forms/delivery-confirmation.form`

4. Chay BOT:

```bash
cd src
npm install
npm run workers
```

Hoac theo doi worker container:

```bash
cd docker
docker compose logs -f workers
```

5. Start process instance `LongChau_OTC_Lab1_Process` trong Tasklist/Cockpit va quay video theo script trong report.

## Trien khai home server

Home server da duoc deploy thanh cong tai:

- Camunda web apps: `http://100.103.107.56:18080/camunda/`
- REST API: `http://100.103.107.56:18080/engine-rest`
- SSH: `ssh ojcloud@100.103.107.56`

Thu muc chay tren server:

```text
/home/ojcloud/deployments/ec201-lab1/24520007-DanNguyenNguyenChuong-Lab1/
```

Neu can dong bo lai code + docker + BPMN/Form len server, chay:

```bash
./deploy-remote.sh
```

Ghi chu:

- Cach truy cap on dinh hien tai la qua Tailscale IP `100.103.107.56`.
- Public IPv4 cua server chua mo duoc port `18080`, nen URL public Internet chua san sang cho truy cap truc tiep.
- Mac dinh worker se gui email qua Mailpit SMTP self-hosted va luu thu tai web inbox `:18025`.

## Topic BOT trong BPMN

| BPMN Service Task | External topic | Worker |
|---|---|---|
| BOT phan tich ton kho | `check-stock` | `src/workers/check-stock-worker.js` |
| BOT giu hang va khoa ton | `reserve-stock` | `src/workers/reserve-stock-worker.js` |
| BOT lap ke hoach giao nhan | `plan-fulfillment` | `src/workers/plan-fulfillment-worker.js` |
| BOT tao lenh giao/nhan hang | `create-delivery` | `src/workers/create-delivery-worker.js` |
| BOT gui email xac nhan / CSKH | `send-notification` | `src/workers/send-notification-worker.js` |
| BOT mo ticket CSKH sau ban | `after-sales` | `src/workers/after-sales-worker.js` |

## Ghi chu

- Camunda Platform 7 duoc chay bang Docker.
- Camunda Modeler dung ban Desktop de ve BPMN/Form va deploy len engine.
- Bot da duoc nang cap theo huong quy trinh phuc tap hon: giu ton, lap ke hoach fulfillment, tao lenh giao nhan, gui email, va xu ly ngoai le sau ban.
- Email worker ho tro 2 che do: Mailpit SMTP self-hosted mac dinh, hoac SMTP ngoai neu khai bao `SMTP_*`.
- File `video.txt` chi can chua link video sau khi quay xong.
