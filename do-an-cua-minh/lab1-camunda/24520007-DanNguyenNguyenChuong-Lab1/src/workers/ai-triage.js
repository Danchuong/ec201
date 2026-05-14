function normalizeToken(value) {
  return String(value || "").trim().toLowerCase();
}

function parseBoolean(value) {
  if (typeof value === "boolean") {
    return value;
  }

  const normalized = normalizeToken(value);
  return ["true", "1", "yes", "y", "co", "có"].includes(normalized);
}

function normalizeRiskLevel(value) {
  const normalized = normalizeToken(value);

  if (["high", "cao", "critical"].includes(normalized)) {
    return "high";
  }

  if (["medium", "mid", "trung_binh", "trung bình"].includes(normalized)) {
    return "medium";
  }

  return "low";
}

function normalizeText(value, fallback = "") {
  const normalized = String(value || "").trim();
  return normalized || fallback;
}

function normalizeConfidence(value) {
  const normalized = normalizeToken(value);

  if (["high", "cao"].includes(normalized)) {
    return "high";
  }

  if (["medium", "mid", "trung_binh", "trung bình"].includes(normalized)) {
    return "medium";
  }

  return "low";
}

function normalizeAgentDecision(value, suggestedConsultation) {
  const normalized = normalizeToken(value);

  if (
    [
      "pharmacist_review_required",
      "needs_pharmacist_review",
      "pharmacist_required",
      "consult"
    ].includes(normalized)
  ) {
    return "pharmacist_review_required";
  }

  if (
    [
      "continue_standard_flow",
      "continue",
      "standard_flow",
      "auto_continue"
    ].includes(normalized)
  ) {
    return "continue_standard_flow";
  }

  return suggestedConsultation
    ? "pharmacist_review_required"
    : "continue_standard_flow";
}

function tryParseJsonObject(text) {
  const source = String(text || "").trim();

  if (!source) {
    return null;
  }

  try {
    return JSON.parse(source);
  } catch (_error) {
    const start = source.indexOf("{");
    const end = source.lastIndexOf("}");

    if (start >= 0 && end > start) {
      try {
        return JSON.parse(source.slice(start, end + 1));
      } catch (_nestedError) {
        return null;
      }
    }
  }

  return null;
}

function heuristicTriage(input) {
  const symptoms = normalizeToken(input.orderSymptoms);
  const note = normalizeToken(input.orderNote);
  const text = `${symptoms} ${note}`.trim();

  const highSignals = [
    "kho tho",
    "khó thở",
    "dau nguc",
    "đau ngực",
    "nuot kho",
    "nuốt khó",
    "co thai",
    "mang thai",
    "tre em",
    "trẻ em"
  ];
  const mediumSignals = [
    "sot",
    "sốt",
    "ho",
    "dau hong",
    "đau họng",
    "di ung",
    "dị ứng",
    "benh nen",
    "bệnh nền"
  ];

  const hasHigh = highSignals.some((signal) => text.includes(signal));
  const hasMedium = mediumSignals.some((signal) => text.includes(signal));
  const priority = normalizeToken(input.orderPriority);
  const isUrgent = ["urgent", "high", "priority"].includes(priority);

  const aiRiskLevel = hasHigh ? "high" : hasMedium || isUrgent ? "medium" : "low";
  const aiSuggestedConsultation = hasHigh || hasMedium;
  const aiSummary = aiSuggestedConsultation
    ? "AI phát hiện mô tả triệu chứng cần dược sĩ rà soát trước khi tiếp tục xử lý đơn OTC."
    : "AI chưa phát hiện dấu hiệu nổi bật, có thể tiếp tục quy trình mặc định nếu thông tin đơn hàng đầy đủ.";
  const aiRedFlags = hasHigh
    ? ["Cần dược sĩ kiểm tra thêm do có dấu hiệu cần tư vấn sâu."]
    : [];
  const aiAgentDecision = aiSuggestedConsultation
    ? "pharmacist_review_required"
    : "continue_standard_flow";
  const aiAgentNextAction = aiSuggestedConsultation
    ? "Chuyển ngay đơn sang dược sĩ để xác nhận triệu chứng, chống chỉ định và gợi ý thuốc OTC phù hợp."
    : "Cho phép đơn tiếp tục qua luồng tồn kho và giao nhận tiêu chuẩn."
  const aiPharmacistBrief = aiSuggestedConsultation
    ? "AI agent phát hiện đơn OTC cần dược sĩ rà soát trước khi chốt do có mô tả triệu chứng đáng chú ý."
    : "AI agent chưa phát hiện rủi ro nổi bật, dược sĩ chỉ cần kiểm tra nhanh nếu cần."
  const aiCustomerAdvice = aiSuggestedConsultation
    ? "Nhà thuốc sẽ xác nhận thêm thông tin triệu chứng trước khi chốt thuốc OTC để đảm bảo an toàn."
    : "Đơn OTC đang được xử lý theo quy trình tiêu chuẩn, vui lòng theo dõi thông báo tiếp theo."

  return {
    aiRiskLevel,
    aiSuggestedConsultation,
    aiSummary,
    aiRedFlags,
    aiAgentDecision,
    aiAgentNextAction,
    aiPharmacistBrief,
    aiCustomerAdvice,
    aiConfidence: hasHigh ? "high" : hasMedium ? "medium" : "low",
    aiSource: "heuristic_fallback",
    aiModelUsed: "heuristic"
  };
}

function normalizeAiPayload(payload, fallback) {
  const source = payload || {};
  const aiSuggestedConsultation =
    source.aiSuggestedConsultation !== undefined
      ? parseBoolean(source.aiSuggestedConsultation)
      : fallback.aiSuggestedConsultation;
  const summary =
    typeof source.aiSummary === "string" && source.aiSummary.trim()
      ? source.aiSummary.trim()
      : fallback.aiSummary;
  const aiRedFlags = Array.isArray(source.aiRedFlags)
    ? source.aiRedFlags.map((item) => String(item).trim()).filter(Boolean).slice(0, 5)
    : fallback.aiRedFlags;
  const aiAgentDecision =
    source.aiAgentDecision !== undefined && String(source.aiAgentDecision).trim()
      ? normalizeAgentDecision(source.aiAgentDecision, aiSuggestedConsultation)
      : aiSuggestedConsultation
        ? "pharmacist_review_required"
        : "continue_standard_flow";

  return {
    aiRiskLevel: normalizeRiskLevel(source.aiRiskLevel || fallback.aiRiskLevel),
    aiSuggestedConsultation,
    aiSummary: summary,
    aiRedFlags,
    aiAgentDecision,
    aiAgentNextAction: normalizeText(source.aiAgentNextAction, fallback.aiAgentNextAction),
    aiPharmacistBrief: normalizeText(source.aiPharmacistBrief, fallback.aiPharmacistBrief),
    aiCustomerAdvice: normalizeText(source.aiCustomerAdvice, fallback.aiCustomerAdvice),
    aiConfidence: normalizeConfidence(source.aiConfidence || fallback.aiConfidence),
    aiSource: source.aiSource || fallback.aiSource,
    aiModelUsed: source.aiModelUsed || fallback.aiModelUsed
  };
}

function buildPrompt(input) {
  return [
    "Bạn là AI agent sàng lọc và điều phối đơn thuốc OTC cho nhà thuốc.",
    "Hãy trả về duy nhất JSON hợp lệ với các khóa:",
    "aiRiskLevel (low|medium|high), aiSuggestedConsultation (boolean), aiSummary (string), aiRedFlags (array string), aiAgentDecision (pharmacist_review_required|continue_standard_flow), aiAgentNextAction (string), aiPharmacistBrief (string), aiCustomerAdvice (string), aiConfidence (low|medium|high).",
    `orderId: ${input.orderId || "UNKNOWN"}`,
    `orderPriority: ${input.orderPriority || "STANDARD"}`,
    `requestedStockStatus: ${input.requestedStockStatus || "IN_STOCK"}`,
    `fulfillmentType: ${input.fulfillmentType || "DELIVERY"}`,
    `orderSymptoms: ${input.orderSymptoms || ""}`,
    `orderNote: ${input.orderNote || ""}`
  ].join("\n");
}

function normalizeEmailPayload(payload, fallback) {
  const source = payload || {};

  return {
    notificationSubject: normalizeText(source.notificationSubject, fallback.notificationSubject),
    notificationBodyText: normalizeText(source.notificationBodyText, fallback.notificationBodyText),
    notificationPreviewText: normalizeText(
      source.notificationPreviewText,
      fallback.notificationPreviewText
    ),
    aiEmailSource: source.aiEmailSource || fallback.aiEmailSource,
    aiEmailModelUsed: source.aiEmailModelUsed || fallback.aiEmailModelUsed,
    aiEmailEnhanced:
      source.aiEmailEnhanced !== undefined
        ? parseBoolean(source.aiEmailEnhanced)
        : fallback.aiEmailEnhanced
  };
}

function buildEmailPrompt(input) {
  return [
    "Bạn là AI agent viết email giao dịch cho nhà thuốc FPT Long Châu.",
    "Hãy trả về duy nhất JSON hợp lệ với các khóa:",
    "notificationSubject (string), notificationBodyText (string), notificationPreviewText (string), aiEmailEnhanced (boolean).",
    "Yêu cầu:",
    "- Viết tiếng Việt, lịch sự, rõ ràng, ngắn gọn.",
    "- Không bịa thêm dữ liệu không có trong đầu vào.",
    "- Giữ đúng bối cảnh email giao dịch, không viết kiểu marketing.",
    `orderId: ${input.orderId || "UNKNOWN"}`,
    `customerName: ${input.customerName || "Quý khách"}`,
    `notificationScenario: ${input.notificationScenario || "delivery_created"}`,
    `fulfillmentType: ${input.fulfillmentType || "delivery"}`,
    `serviceLevel: ${input.serviceLevel || ""}`,
    `shipmentId: ${input.shipmentId || ""}`,
    `pickupCode: ${input.pickupCode || ""}`,
    `afterSalesTicketId: ${input.afterSalesTicketId || ""}`,
    `deliveryResult: ${input.deliveryResult || ""}`,
    `aiRiskLevel: ${input.aiRiskLevel || ""}`,
    `aiSummary: ${input.aiSummary || ""}`,
    `aiAgentDecision: ${input.aiAgentDecision || ""}`,
    `aiAgentNextAction: ${input.aiAgentNextAction || ""}`,
    `aiCustomerAdvice: ${input.aiCustomerAdvice || ""}`,
    `fallbackSubject: ${input.notificationSubject || ""}`,
    `fallbackBody: ${input.notificationBodyText || ""}`
  ].join("\n");
}

async function enhanceNotificationWithAI(input, options = {}) {
  const fallback = {
    notificationSubject: normalizeText(input.notificationSubject),
    notificationBodyText: normalizeText(input.notificationBodyText),
    notificationPreviewText: normalizeText(input.notificationPreviewText),
    aiEmailSource: "template_fallback",
    aiEmailModelUsed: "template",
    aiEmailEnhanced: false
  };
  const apiKey = options.apiKey || process.env.AI_API_KEY || "";
  const apiBaseUrl = (options.apiBaseUrl || process.env.AI_API_BASE_URL || "").trim();
  const model = (options.model || process.env.AI_MODEL || "gpt-5.4").trim();
  const fetchImpl = options.fetchImpl || global.fetch;

  if (!apiKey || !apiBaseUrl || typeof fetchImpl !== "function") {
    return fallback;
  }

  const response = await fetchImpl(`${apiBaseUrl.replace(/\/$/, "")}/v1/chat/completions`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      model,
      temperature: 0.2,
      messages: [
        {
          role: "system",
          content:
            "Bạn trả về duy nhất một object JSON hợp lệ, ngắn gọn, không có markdown, không giải thích thêm."
        },
        {
          role: "user",
          content: buildEmailPrompt(input)
        }
      ]
    })
  });

  if (!response.ok) {
    throw new Error(`AI API error ${response.status}`);
  }

  const data = await response.json();
  const content = data?.choices?.[0]?.message?.content || "";
  const parsed = tryParseJsonObject(content);

  if (!parsed) {
    return fallback;
  }

  return normalizeEmailPayload(
    {
      ...parsed,
      aiEmailSource: "openai_api",
      aiEmailModelUsed: model
    },
    fallback
  );
}

async function analyzeOrderWithAI(input, options = {}) {
  const fallback = heuristicTriage(input);
  const apiKey = options.apiKey || process.env.AI_API_KEY || "";
  const apiBaseUrl = (options.apiBaseUrl || process.env.AI_API_BASE_URL || "").trim();
  const model = (options.model || process.env.AI_MODEL || "gpt-5.4").trim();
  const fetchImpl = options.fetchImpl || global.fetch;

  if (!apiKey || !apiBaseUrl || typeof fetchImpl !== "function") {
    return fallback;
  }

  const response = await fetchImpl(`${apiBaseUrl.replace(/\/$/, "")}/v1/chat/completions`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      model,
      temperature: 0,
      messages: [
        {
          role: "system",
          content:
            "Bạn trả về duy nhất một object JSON hợp lệ, ngắn gọn, không có markdown, không giải thích thêm."
        },
        {
          role: "user",
          content: buildPrompt(input)
        }
      ]
    })
  });

  if (!response.ok) {
    throw new Error(`AI API error ${response.status}`);
  }

  const data = await response.json();
  const content = data?.choices?.[0]?.message?.content || "";
  const parsed = tryParseJsonObject(content);

  if (!parsed) {
    return fallback;
  }

  return normalizeAiPayload(
    {
      ...parsed,
      aiSource: "openai_api",
      aiModelUsed: model
    },
    fallback
  );
}

module.exports = {
  analyzeOrderWithAI,
  enhanceNotificationWithAI,
  heuristicTriage,
  normalizeAiPayload,
  normalizeEmailPayload,
  parseBoolean,
  normalizeText,
  tryParseJsonObject
};
