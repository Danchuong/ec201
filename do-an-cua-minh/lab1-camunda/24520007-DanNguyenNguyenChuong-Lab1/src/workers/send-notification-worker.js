const nodemailer = require("nodemailer");

const {
  completeTask,
  createClient,
  failTask,
  getVariable,
  nowIso
} = require("./worker-utils");
const { buildNotificationPayload } = require("./bot-logic");
const { enhanceNotificationWithAI } = require("./ai-triage");

const TOPIC = "send-notification";
const client = createClient("lab1-send-notification-worker");

function smtpEnabled() {
  return Boolean(process.env.SMTP_HOST && process.env.SMTP_FROM);
}

function smtpConfig() {
  return {
    host: process.env.SMTP_HOST,
    port: Number.parseInt(process.env.SMTP_PORT || "587", 10),
    secure: String(process.env.SMTP_SECURE || "false").toLowerCase() === "true",
    auth:
      process.env.SMTP_USER && process.env.SMTP_PASS
        ? {
            user: process.env.SMTP_USER,
            pass: process.env.SMTP_PASS
          }
        : undefined
  };
}

async function sendEmail(payload) {
  const transport = nodemailer.createTransport(smtpConfig());
  const info = await transport.sendMail({
    from: process.env.SMTP_FROM,
    to: payload.notificationRecipient,
    subject: payload.notificationSubject,
    text: payload.notificationBodyText
  });

  return {
    notificationStatus: "email_sent",
    notificationMessageId: info.messageId || null
  };
}

client.subscribe(TOPIC, async ({ task, taskService }) => {
  try {
    const orderId = getVariable(task, "orderId", "UNKNOWN");
    const basePayload = buildNotificationPayload({
      orderId,
      customerName: getVariable(task, "customerName", "Quý khách"),
      customerEmail: getVariable(task, "customerEmail", ""),
      phone: getVariable(task, "phone", ""),
      notificationScenario: getVariable(task, "notificationScenario", "delivery_created"),
      fulfillmentType: getVariable(task, "fulfillmentType", "delivery"),
      shipmentId: getVariable(task, "shipmentId", ""),
      pickupCode: getVariable(task, "pickupCode", ""),
      serviceLevel: getVariable(task, "serviceLevel", "standard_4h"),
      aiRiskLevel: getVariable(task, "aiRiskLevel", ""),
      aiSummary: getVariable(task, "aiSummary", ""),
      afterSalesTicketId: getVariable(task, "afterSalesTicketId", ""),
      deliveryResult: getVariable(task, "deliveryResult", "")
    });
    let payload = {
      ...basePayload,
      aiEmailSource: "template_fallback",
      aiEmailModelUsed: "template",
      aiEmailEnhanced: false
    };

    if (basePayload.notificationChannel === "email") {
      try {
        const aiEmail = await enhanceNotificationWithAI({
          orderId,
          customerName: getVariable(task, "customerName", "Quý khách"),
          notificationScenario: basePayload.notificationScenario,
          fulfillmentType: getVariable(task, "fulfillmentType", "delivery"),
          serviceLevel: getVariable(task, "serviceLevel", "standard_4h"),
          shipmentId: getVariable(task, "shipmentId", ""),
          pickupCode: getVariable(task, "pickupCode", ""),
          afterSalesTicketId: getVariable(task, "afterSalesTicketId", ""),
          deliveryResult: getVariable(task, "deliveryResult", ""),
          aiRiskLevel: getVariable(task, "aiRiskLevel", ""),
          aiSummary: getVariable(task, "aiSummary", ""),
          aiAgentDecision: getVariable(task, "aiAgentDecision", ""),
          aiAgentNextAction: getVariable(task, "aiAgentNextAction", ""),
          aiCustomerAdvice: getVariable(task, "aiCustomerAdvice", ""),
          notificationSubject: basePayload.notificationSubject,
          notificationBodyText: basePayload.notificationBodyText,
          notificationPreviewText: basePayload.notificationPreviewText
        });

        payload = {
          ...basePayload,
          ...aiEmail
        };
      } catch (error) {
        console.warn(
          `[BOT ${TOPIC}] orderId=${orderId} ai_email_error=${error.message} fallback=template`
        );
      }
    }

    let deliveryResult = {
      notificationStatus: "mock_sent",
      notificationMessageId: null
    };

    if (payload.notificationChannel === "email" && smtpEnabled()) {
      try {
        deliveryResult = await sendEmail(payload);
      } catch (error) {
        console.warn(
          `[BOT ${TOPIC}] orderId=${orderId} smtp_error=${error.message} fallback=mock_sent`
        );
        deliveryResult = {
          notificationStatus: "mock_sent_after_smtp_error",
          notificationMessageId: null
        };
      }
    }

    console.log(
      `[BOT ${TOPIC}] orderId=${orderId} scenario=${payload.notificationScenario} channel=${payload.notificationChannel} recipient=${payload.notificationRecipient} aiEmail=${payload.aiEmailSource}`
    );

    await completeTask(taskService, task, {
      ...payload,
      ...deliveryResult,
      notificationSentAt: nowIso()
    });
  } catch (error) {
    await failTask(taskService, task, TOPIC, error);
  }
});
