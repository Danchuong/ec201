const {
  completeTask,
  createClient,
  failTask,
  getVariable,
  nowIso
} = require("./worker-utils");
const { buildFulfillmentPlan } = require("./bot-logic");

const TOPIC = "plan-fulfillment";
const client = createClient("lab1-plan-fulfillment-worker");

client.subscribe(TOPIC, async ({ task, taskService }) => {
  try {
    const orderId = getVariable(task, "orderId", "UNKNOWN");
    const payload = buildFulfillmentPlan({
      orderId,
      fulfillmentType: getVariable(task, "fulfillmentType", "DELIVERY"),
      orderPriority: getVariable(task, "orderPriority", "STANDARD"),
      stockDecision: getVariable(task, "stockDecision", "reserve_now")
    });

    console.log(
      `[BOT ${TOPIC}] orderId=${orderId} serviceLevel=${payload.serviceLevel} provider=${payload.deliveryProvider}`
    );

    await completeTask(taskService, task, {
      ...payload,
      fulfillmentPlannedAt: nowIso()
    });
  } catch (error) {
    await failTask(taskService, task, TOPIC, error);
  }
});
