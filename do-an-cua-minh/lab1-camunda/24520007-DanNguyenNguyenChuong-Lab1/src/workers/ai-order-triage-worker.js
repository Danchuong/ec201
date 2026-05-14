const {
  completeTask,
  createClient,
  failTask,
  getVariable,
  nowIso
} = require("./worker-utils");
const { analyzeOrderWithAI } = require("./ai-triage");

const TOPIC = "ai-order-triage";
const client = createClient("lab1-ai-order-triage-worker");

client.subscribe(TOPIC, async ({ task, taskService }) => {
  try {
    const orderId = getVariable(task, "orderId", "UNKNOWN");
    const payload = await analyzeOrderWithAI({
      orderId,
      orderPriority: getVariable(task, "orderPriority", "STANDARD"),
      requestedStockStatus: getVariable(task, "requestedStockStatus", "IN_STOCK"),
      fulfillmentType: getVariable(task, "fulfillmentType", "DELIVERY"),
      orderSymptoms: getVariable(task, "orderSymptoms", ""),
      orderNote: getVariable(task, "orderNote", "")
    });

    console.log(
      `[AI AGENT ${TOPIC}] orderId=${orderId} risk=${payload.aiRiskLevel} suggestedConsultation=${payload.aiSuggestedConsultation} decision=${payload.aiAgentDecision} source=${payload.aiSource}`
    );

    await completeTask(taskService, task, {
      ...payload,
      aiReviewedAt: nowIso()
    });
  } catch (error) {
    await failTask(taskService, task, TOPIC, error);
  }
});
