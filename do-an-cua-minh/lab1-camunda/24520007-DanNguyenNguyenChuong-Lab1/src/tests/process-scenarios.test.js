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

test("full urgent happy path produces reservation, delivery, and notification artifacts", () => {
  const stock = buildStockAssessment({
    orderId: "LC-2001",
    requestedStockStatus: "in_stock",
    orderPriority: "URGENT"
  });
  const reservation = buildReservationPayload({
    orderId: "LC-2001",
    stockDecision: stock.stockDecision,
    stockStatus: stock.stockStatus,
    orderPriority: "URGENT"
  });
  const plan = buildFulfillmentPlan({
    orderId: "LC-2001",
    fulfillmentType: "DELIVERY",
    orderPriority: "URGENT",
    stockDecision: stock.stockDecision
  });
  const delivery = buildDeliveryPayload({
    orderId: "LC-2001",
    fulfillmentType: plan.fulfillmentType,
    deliveryProvider: plan.deliveryProvider,
    serviceLevel: plan.serviceLevel
  });
  const notification = buildNotificationPayload({
    orderId: "LC-2001",
    customerName: "Pham Thi B",
    customerEmail: "b@example.com",
    notificationScenario: plan.notificationScenario,
    fulfillmentType: plan.fulfillmentType,
    shipmentId: delivery.shipmentId,
    serviceLevel: plan.serviceLevel
  });

  assert.equal(stock.stockDecision, "reserve_now");
  assert.equal(reservation.allocationStatus, "reserved_local");
  assert.equal(plan.serviceLevel, "same_day");
  assert.equal(delivery.deliveryStatus, "created");
  assert.equal(notification.notificationTemplate, "order-confirmation");
});

test("failed delivery path opens after-sales flow and follow-up email", () => {
  const afterSales = buildAfterSalesPayload({
    orderId: "LC-2002",
    deliveryResult: "FAILED",
    orderPriority: "STANDARD"
  });
  const notification = buildNotificationPayload({
    orderId: "LC-2002",
    customerName: "Tran Thi C",
    customerEmail: "c@example.com",
    notificationScenario: afterSales.notificationScenario,
    afterSalesTicketId: afterSales.afterSalesTicketId,
    deliveryResult: "FAILED"
  });

  assert.equal(afterSales.afterSalesStatus, "opened");
  assert.equal(afterSales.followUpAction, "contact_customer");
  assert.equal(notification.notificationTemplate, "after-sales-follow-up");
  assert.match(notification.notificationBodyText, /CSKH-/);
});
