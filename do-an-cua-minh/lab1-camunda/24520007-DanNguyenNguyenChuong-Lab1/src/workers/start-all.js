require("./ai-order-triage-worker");
require("./check-stock-worker");
require("./reserve-stock-worker");
require("./plan-fulfillment-worker");
require("./create-delivery-worker");
require("./send-notification-worker");
require("./after-sales-worker");

console.log(
  "[BOT lab1] started workers: ai-order-triage, check-stock, reserve-stock, plan-fulfillment, create-delivery, send-notification, after-sales"
);
