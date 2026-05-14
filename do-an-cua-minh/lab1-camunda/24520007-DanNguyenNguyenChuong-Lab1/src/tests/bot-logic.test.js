const test = require("node:test");
const assert = require("node:assert/strict");

const {
  buildAfterSalesPayload,
  buildDeliveryPayload,
  buildFulfillmentPlan,
  buildNotificationPayload,
  buildReservationPayload,
  buildStockAssessment
} = require("../workers/bot-logic");

test("buildStockAssessment returns urgent hub sourcing decision for out-of-stock order", () => {
  const assessment = buildStockAssessment({
    orderId: "LC-1001",
    requestedStockStatus: "out_of_stock",
    orderPriority: "URGENT"
  });

  assert.equal(assessment.stockStatus, "out_of_stock");
  assert.equal(assessment.stockDecision, "source_from_hub");
  assert.equal(assessment.restockEtaMinutes, 30);
  assert.equal(assessment.inventoryHoldType, "priority_hold");
});

test("buildStockAssessment suggests an alternative when pharmacy marks partial availability", () => {
  const assessment = buildStockAssessment({
    orderId: "LC-1002",
    requestedStockStatus: "alternative_available",
    orderPriority: "STANDARD"
  });

  assert.equal(assessment.stockStatus, "alternative_available");
  assert.equal(assessment.stockDecision, "suggest_alternative");
  assert.match(assessment.stockNote, /gợi ý sản phẩm thay thế/i);
});

test("buildReservationPayload allocates from hub for sourced inventory", () => {
  const reservation = buildReservationPayload({
    orderId: "LC-1003",
    stockDecision: "source_from_hub",
    stockStatus: "out_of_stock",
    orderPriority: "URGENT"
  });

  assert.equal(reservation.allocationStatus, "allocated_from_hub");
  assert.equal(reservation.warehouseCode, "HUB-HCM-01");
  assert.equal(reservation.escalationLevel, "high");
  assert.match(reservation.reservationId, /^RSV-/);
});

test("buildFulfillmentPlan chooses express delivery lane for urgent delivery orders", () => {
  const plan = buildFulfillmentPlan({
    orderId: "LC-1004",
    fulfillmentType: "DELIVERY",
    orderPriority: "URGENT",
    stockDecision: "reserve_now"
  });

  assert.equal(plan.fulfillmentType, "delivery");
  assert.equal(plan.serviceLevel, "same_day");
  assert.equal(plan.deliveryProvider, "GrabExpress OTC");
  assert.equal(plan.packingLane, "priority_otc_lane");
  assert.equal(plan.notificationScenario, "delivery_created");
});

test("buildDeliveryPayload creates pickup code for pickup flow", () => {
  const payload = buildDeliveryPayload({
    orderId: "LC-1005",
    fulfillmentType: "pickup",
    deliveryProvider: "Long Chau Counter",
    serviceLevel: "scheduled_pickup"
  });

  assert.equal(payload.deliveryStatus, "pickup_ready");
  assert.match(payload.pickupCode, /^PICK-/);
  assert.equal(payload.deliveryProvider, "Long Chau Counter");
});

test("buildAfterSalesPayload raises high escalation for refused urgent orders", () => {
  const payload = buildAfterSalesPayload({
    orderId: "LC-1006",
    deliveryResult: "REFUSED",
    orderPriority: "URGENT"
  });

  assert.equal(payload.ticketType, "delivery_failed");
  assert.equal(payload.escalationLevel, "high");
  assert.equal(payload.followUpAction, "pharmacist_callback");
  assert.equal(payload.notificationScenario, "after_sales_follow_up");
});

test("buildNotificationPayload creates confirmation email for successful delivery orchestration", () => {
  const payload = buildNotificationPayload({
    orderId: "LC-1007",
    customerName: "Nguyen Van A",
    customerEmail: "vana@example.com",
    notificationScenario: "delivery_created",
    fulfillmentType: "delivery",
    shipmentId: "SHIP-LC1007",
    serviceLevel: "same_day",
    aiRiskLevel: "medium",
    aiSummary: "AI khuyến nghị dược sĩ xác nhận thành phần và liều dùng.",
    aiCustomerAdvice: "Vui lòng chờ dược sĩ xác nhận triệu chứng trước khi giao."
  });

  assert.equal(payload.notificationChannel, "email");
  assert.equal(payload.notificationTemplate, "order-confirmation");
  assert.equal(payload.notificationRecipient, "vana@example.com");
  assert.match(payload.notificationSubject, /LC-1007/);
  assert.match(payload.notificationBodyText, /Mức sàng lọc AI: MEDIUM/);
  assert.match(payload.notificationBodyText, /AI khuyến nghị dược sĩ xác nhận/);
  assert.match(payload.notificationBodyText, /Lưu ý từ AI agent/);
});
