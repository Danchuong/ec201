const {
  completeTask,
  createClient,
  failTask,
  getVariable,
  nowIso
} = require("./worker-utils");
const { buildStockAssessment } = require("./bot-logic");

const TOPIC = "check-stock";
const client = createClient("lab1-check-stock-worker");

client.subscribe(TOPIC, async ({ task, taskService }) => {
  try {
    const orderId = getVariable(task, "orderId", "UNKNOWN");
    const assessment = buildStockAssessment({
      orderId,
      requestedStockStatus: getVariable(
        task,
        "requestedStockStatus",
        process.env.DEMO_STOCK_STATUS || "in_stock"
      ),
      orderPriority: getVariable(task, "orderPriority", "STANDARD")
    });

    console.log(
      `[BOT ${TOPIC}] orderId=${orderId} stockStatus=${assessment.stockStatus} decision=${assessment.stockDecision}`
    );

    await completeTask(taskService, task, {
      ...assessment,
      stockCheckedAt: nowIso(),
      stockCheckPolicy: "multi-step_inventory_bot"
    });
  } catch (error) {
    await failTask(taskService, task, TOPIC, error);
  }
});
