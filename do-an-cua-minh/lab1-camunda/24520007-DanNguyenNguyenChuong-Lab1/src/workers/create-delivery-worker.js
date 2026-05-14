const {
  completeTask,
  createClient,
  failTask,
  getVariable,
  nowIso
} = require("./worker-utils");
const { buildDeliveryPayload } = require("./bot-logic");

const TOPIC = "create-delivery";
const client = createClient("lab1-create-delivery-worker");

client.subscribe(TOPIC, async ({ task, taskService }) => {
  try {
    const orderId = getVariable(task, "orderId", "UNKNOWN");
    const payload = buildDeliveryPayload({
      orderId,
      fulfillmentType: getVariable(task, "fulfillmentType", "delivery"),
      deliveryProvider: getVariable(
        task,
        "deliveryProvider",
        process.env.DEMO_DELIVERY_PROVIDER || "Long Chau Delivery"
      ),
      serviceLevel: getVariable(task, "serviceLevel", "standard_4h")
    });

    console.log(
      `[BOT ${TOPIC}] orderId=${orderId} fulfillmentType=${payload.fulfillmentType} deliveryStatus=${payload.deliveryStatus}`
    );

    await completeTask(taskService, task, {
      ...payload,
      notificationScenario: "delivery_created",
      deliveryCreatedAt: nowIso()
    });
  } catch (error) {
    await failTask(taskService, task, TOPIC, error);
  }
});
