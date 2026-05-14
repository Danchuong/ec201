# Run Camunda 7 Lab 1

## 1. Start Camunda Platform 7

From this `docker/` folder:

```bash
docker compose up -d
```

Open:

- Welcome page: http://localhost:18080/
- Camunda web apps: http://localhost:18080/camunda/
- REST API used by workers: http://localhost:18080/engine-rest
- Mailpit inbox UI: http://localhost:18025/
- Home server via Tailscale: http://100.103.107.56:18080/camunda/
- Worker container logs: `docker compose logs -f workers`

This compose file can also run the external task workers in Docker. The
`workers` service connects to Camunda through the internal Docker network at
`http://camunda:8080/engine-rest`.

Email notifications use a self-hosted Mailpit SMTP server by default:

- SMTP host inside Docker: `mailpit`
- SMTP port inside Docker: `1025`
- Inbox UI: `http://localhost:18025/`

If the web apps ask for a login, use the demo account from the Camunda run image.

## 2. Configure the BPMN service tasks

In Camunda Modeler, set each automated Service Task to External implementation and use these topic names:

| Service task | External task topic |
|---|---|
| AI agent triage/orchestration | `ai-order-triage` |
| Check stock | `check-stock` |
| Reserve stock | `reserve-stock` |
| Plan fulfillment | `plan-fulfillment` |
| Create delivery | `create-delivery` |
| Send notification | `send-notification` |
| Open after-sales ticket | `after-sales` |

Deploy the BPMN to the running Camunda 7 engine, then start a process instance.

## 3. Start the Node.js workers

From the sibling `src/` folder:

```bash
npm install
npm run start:ai-order-triage
npm run start:check-stock
```

Open more terminal tabs in the same `src/` folder:

```bash
npm run start:check-stock
npm run start:create-delivery
npm run start:after-sales
```

Neu muon chay tung worker moi:

```bash
npm run start:reserve-stock
npm run start:plan-fulfillment
npm run start:send-notification
```

On macOS/Linux, all workers can also be started from one terminal:

```bash
npm run start:all
```

By default the workers connect to `http://localhost:18080/engine-rest`. Override it when Camunda is running elsewhere:

```bash
CAMUNDA_BASE_URL=http://your-server:8080/engine-rest npm run start:all
```

Neu muon bat AI agent that qua endpoint OpenAI-compatible:

```bash
AI_API_BASE_URL=http://your-host:8317
AI_API_KEY=your-secret-key
AI_MODEL=gpt-5.4
CAMUNDA_BASE_URL=http://localhost:18080/engine-rest npm run start:all
```

Neu khong khai bao `AI_API_*`, worker `ai-order-triage` van chay bang heuristic fallback de quy trinh khong bi dung.

AI agent hien tai co 2 nhom hanh vi tu dong:

1. **AI agent sàng lọc và điều phối đơn OTC**
   - đọc triệu chứng + ghi chú
   - tự đánh giá `aiRiskLevel`
   - tự quyết định `aiAgentDecision`
   - tự ghi `aiAgentNextAction`, `aiPharmacistBrief`, `aiCustomerAdvice`
   - có thể tự đẩy luồng sang dược sĩ dù người dùng không tick tay

2. **AI agent soạn email giao dịch**
   - cá nhân hóa `notificationSubject`
   - viết lại `notificationBodyText`
   - tận dụng kết quả từ AI agent sàng lọc để diễn giải cho khách

To run the workers in Docker instead of a local Node.js process:

```bash
docker compose up -d --build workers
docker compose logs -f workers
```

## 4. Remote home server

Remote deploy da duoc xac nhan tren:

- Web apps: `http://100.103.107.56:18080/camunda/`
- REST API: `http://100.103.107.56:18080/engine-rest`
- Mail inbox UI: `http://100.103.107.56:18025/`
- SSH: `ssh ojcloud@100.103.107.56`

Thu muc chay tren server:

```text
/home/ojcloud/deployments/ec201-lab1/24520007-DanNguyenNguyenChuong-Lab1/docker
```

De dong bo lai source + docker + BPMN/Form len home server:

```bash
cd ..
./deploy-remote.sh
```

Script se tu dong:

1. `rsync` du an len server
2. `docker compose up -d --build`
3. doi engine healthy
4. deploy lai `.bpmn` va `.form` qua REST API

Mac dinh worker gui email qua Mailpit self-hosted. Neu can gui email ra ngoai that su qua SMTP provider, truyen them bien moi truong cho service `workers`:

```bash
SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_SECURE=false
SMTP_USER=your-user
SMTP_PASS=your-pass
SMTP_FROM=no-reply@example.com
```

Neu khong override `SMTP_*`, Mailpit van nhan thu that qua SMTP noi bo va hien trong inbox web. Day la cach demo on dinh nhat cho lab.

## 5. Luu y ve public access

- Dia chi `100.103.107.56` la Tailscale IP, dang truy cap duoc on dinh.
- Public IPv4 cua server hien chua mo duoc port `18080`, nen neu can link truy cap truc tiep tu Internet thi phai mo them router/NAT hoac `tailscale funnel` bang quyen `sudo`.

## 6. Demo variables

The workers read common process variables such as `orderId`, `fulfillmentType`, `requestedStockStatus`, `deliveryResult`, and `ticketType`.

The workers write these variables back to Camunda:

| Worker | Variables written |
|---|---|
| `check-stock` | `stockStatus`, `stockDecision`, `restockEtaMinutes`, `inventoryHoldType`, `stockCheckedAt`, `stockNote` |
| `ai-order-triage` | `aiRiskLevel`, `aiSuggestedConsultation`, `aiSummary`, `aiRedFlags`, `aiAgentDecision`, `aiAgentNextAction`, `aiPharmacistBrief`, `aiCustomerAdvice`, `aiConfidence`, `aiSource`, `aiModelUsed`, `aiReviewedAt` |
| `reserve-stock` | `reservationId`, `allocationStatus`, `allocationMode`, `warehouseCode`, `reservedAt` |
| `plan-fulfillment` | `serviceLevel`, `deliveryProvider`, `packingLane`, `promisedWindow`, `notificationScenario` |
| `create-delivery` | `fulfillmentType`, `deliveryStatus`, `deliveryCreatedAt`, `shipmentId` or `pickupCode`, `deliveryNote` |
| `send-notification` | `notificationChannel`, `notificationTemplate`, `notificationSubject`, `notificationBodyText`, `notificationStatus`, `aiEmailSource`, `aiEmailModelUsed`, `aiEmailEnhanced`, `notificationSentAt` |
| `after-sales` | `afterSalesTicketId`, `afterSalesStatus`, `afterSalesOpenedAt`, `ticketType`, `followUpAction`, `compensationType` |

For video/demo control, set:

```bash
DEMO_STOCK_STATUS=in_stock npm run start:check-stock
DEMO_STOCK_STATUS=partial npm run start:check-stock
DEMO_STOCK_STATUS=out_of_stock npm run start:check-stock
```

Expected log examples:

```text
[AI AGENT ai-order-triage] orderId=LC-001 risk=medium suggestedConsultation=true decision=pharmacist_review_required source=openai_api
[BOT check-stock] orderId=LC-001 stockStatus=in_stock
[BOT reserve-stock] orderId=LC-001 allocationStatus=reserved_local warehouse=STORE-HCM-01
[BOT plan-fulfillment] orderId=LC-001 serviceLevel=same_day provider=GrabExpress OTC
[BOT create-delivery] orderId=LC-001 fulfillmentType=delivery
[BOT send-notification] orderId=LC-001 scenario=delivery_created channel=email recipient=customer@example.com aiEmail=openai_api
[BOT after-sales] orderId=LC-005 ticketId=CSKH-LC005 ticketType=delivery_failed
```
