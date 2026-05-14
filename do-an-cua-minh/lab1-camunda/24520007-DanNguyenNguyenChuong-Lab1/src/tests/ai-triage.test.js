const test = require("node:test");
const assert = require("node:assert/strict");

const {
  analyzeOrderWithAI,
  enhanceNotificationWithAI,
  heuristicTriage,
  normalizeAiPayload,
  normalizeEmailPayload,
  parseBoolean,
  tryParseJsonObject
} = require("../workers/ai-triage");

test("heuristicTriage suggests consultation for symptom-rich OTC order", () => {
  const payload = heuristicTriage({
    orderPriority: "URGENT",
    orderSymptoms: "Khách ho nhiều, đau họng, sốt nhẹ 38 độ",
    orderNote: "Cần giao gấp trong sáng nay"
  });

  assert.equal(payload.aiRiskLevel, "medium");
  assert.equal(payload.aiSuggestedConsultation, true);
  assert.equal(payload.aiAgentDecision, "pharmacist_review_required");
  assert.match(payload.aiAgentNextAction, /dược sĩ/i);
  assert.equal(payload.aiSource, "heuristic_fallback");
});

test("normalizeAiPayload coerces string boolean and risk level", () => {
  const normalized = normalizeAiPayload(
    {
      aiRiskLevel: "HIGH",
      aiSuggestedConsultation: "true",
      aiSummary: "Can duoc si xem lai.",
      aiRedFlags: ["Kho tho", "Sot cao"]
    },
    heuristicTriage({})
  );

  assert.equal(normalized.aiRiskLevel, "high");
  assert.equal(normalized.aiSuggestedConsultation, true);
  assert.equal(normalized.aiAgentDecision, "pharmacist_review_required");
  assert.deepEqual(normalized.aiRedFlags, ["Kho tho", "Sot cao"]);
});

test("tryParseJsonObject extracts JSON object from wrapped text", () => {
  const parsed = tryParseJsonObject("Result: {\"aiRiskLevel\":\"low\",\"aiSuggestedConsultation\":false}");

  assert.deepEqual(parsed, {
    aiRiskLevel: "low",
    aiSuggestedConsultation: false
  });
});

test("analyzeOrderWithAI falls back when API is unavailable", async () => {
  const payload = await analyzeOrderWithAI(
    {
      orderPriority: "STANDARD",
      orderSymptoms: "Khách chỉ mua vitamin tổng hợp",
      orderNote: ""
    },
    {
      fetchImpl: async () => {
        throw new Error("network down");
      }
    }
  );

  assert.equal(payload.aiSource, "heuristic_fallback");
  assert.equal(typeof payload.aiSuggestedConsultation, "boolean");
});

test("normalizeEmailPayload keeps fallback values when AI payload is incomplete", () => {
  const normalized = normalizeEmailPayload(
    {
      notificationSubject: "  ",
      aiEmailEnhanced: "true"
    },
    {
      notificationSubject: "Fallback subject",
      notificationBodyText: "Fallback body",
      notificationPreviewText: "Fallback preview",
      aiEmailSource: "template_fallback",
      aiEmailModelUsed: "template",
      aiEmailEnhanced: false
    }
  );

  assert.equal(normalized.notificationSubject, "Fallback subject");
  assert.equal(normalized.notificationBodyText, "Fallback body");
  assert.equal(normalized.aiEmailEnhanced, true);
});

test("enhanceNotificationWithAI falls back cleanly when AI config is missing", async () => {
  const payload = await enhanceNotificationWithAI({
    notificationSubject: "Đơn OTC LC-01",
    notificationBodyText: "Body mặc định",
    notificationPreviewText: "Preview mặc định"
  });

  assert.equal(payload.notificationSubject, "Đơn OTC LC-01");
  assert.equal(payload.aiEmailSource, "template_fallback");
  assert.equal(payload.aiEmailEnhanced, false);
});

test("enhanceNotificationWithAI accepts valid JSON from model", async () => {
  const payload = await enhanceNotificationWithAI(
    {
      orderId: "LC-01",
      customerName: "Nguyen Van A",
      notificationScenario: "delivery_created",
      notificationSubject: "Fallback subject",
      notificationBodyText: "Fallback body",
      notificationPreviewText: "Fallback preview"
    },
    {
      apiBaseUrl: "http://example.test",
      apiKey: "secret",
      model: "gpt-5.4",
      fetchImpl: async () => ({
        ok: true,
        async json() {
          return {
            choices: [
              {
                message: {
                  content: JSON.stringify({
                    notificationSubject: "AI subject",
                    notificationBodyText: "AI body",
                    notificationPreviewText: "AI preview",
                    aiEmailEnhanced: true
                  })
                }
              }
            ]
          };
        }
      })
    }
  );

  assert.equal(payload.notificationSubject, "AI subject");
  assert.equal(payload.notificationBodyText, "AI body");
  assert.equal(payload.aiEmailSource, "openai_api");
  assert.equal(payload.aiEmailEnhanced, true);
});

test("parseBoolean handles common text forms", () => {
  assert.equal(parseBoolean("true"), true);
  assert.equal(parseBoolean("Có"), true);
  assert.equal(parseBoolean("false"), false);
});
