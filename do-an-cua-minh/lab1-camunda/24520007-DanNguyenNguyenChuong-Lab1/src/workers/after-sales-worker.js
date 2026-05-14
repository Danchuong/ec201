const {
  completeTask,
  createClient,
  failTask,
  getVariable,
  nowIso
} = require("./worker-utils");
const { buildAfterSalesPayload } = require("./bot-logic");

const TOPIC = "after-sales";
const client = createClient("lab1-after-sales-worker");

client.subscribe(TOPIC, async ({ task, taskService }) => {
  try {
    const orderId = getVariable(task, "orderId", "UNKNOWN");
    const payload = buildAfterSalesPayload({
      orderId,
      deliveryResult: getVariable(task, "deliveryResult", "failed"),
      orderPriority: getVariable(task, "orderPriority", "STANDARD"),
      ticketType: getVariable(task, "ticketType", null)
    });

    console.log(
      `[BOT ${TOPIC}] orderId=${orderId} ticketId=${payload.afterSalesTicketId} escalation=${payload.escalationLevel}`
    );

    await completeTask(taskService, task, {
      ...payload,
      afterSalesOpenedAt: nowIso(),
      afterSalesQueue: payload.escalationLevel === "high" ? "vip_support" : "standard_support"
    });
  } catch (error) {
    await failTask(taskService, task, TOPIC, error);
  }
});
