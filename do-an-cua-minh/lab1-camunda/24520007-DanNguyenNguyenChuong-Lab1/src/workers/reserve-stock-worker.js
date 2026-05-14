const {
  completeTask,
  createClient,
  failTask,
  getVariable,
  nowIso
} = require("./worker-utils");
const { buildReservationPayload } = require("./bot-logic");

const TOPIC = "reserve-stock";
const client = createClient("lab1-reserve-stock-worker");

client.subscribe(TOPIC, async ({ task, taskService }) => {
  try {
    const orderId = getVariable(task, "orderId", "UNKNOWN");
    const payload = buildReservationPayload({
      orderId,
      stockDecision: getVariable(task, "stockDecision", "reserve_now"),
      stockStatus: getVariable(task, "stockStatus", "in_stock"),
      orderPriority: getVariable(task, "orderPriority", "STANDARD")
    });

    console.log(
      `[BOT ${TOPIC}] orderId=${orderId} allocationStatus=${payload.allocationStatus} warehouse=${payload.warehouseCode}`
    );

    await completeTask(taskService, task, {
      ...payload,
      reservedAt: nowIso()
    });
  } catch (error) {
    await failTask(taskService, task, TOPIC, error);
  }
});
