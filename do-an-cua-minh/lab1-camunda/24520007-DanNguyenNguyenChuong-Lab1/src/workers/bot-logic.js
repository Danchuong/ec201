function normalizeToken(value) {
  return String(value || "").trim().toLowerCase();
}

function compactIdPart(value, fallback) {
  return String(value || fallback)
    .replace(/[^a-zA-Z0-9]/g, "")
    .slice(-6)
    .toUpperCase();
}

function normalizePriority(value) {
  return ["urgent", "high", "priority"].includes(normalizeToken(value))
    ? "URGENT"
    : "STANDARD";
}

function normalizeStockStatus(value) {
  const normalized = normalizeToken(value);

  if (["available", "in_stock", "instock"].includes(normalized)) {
    return "in_stock";
  }

  if (["out_of_stock", "out-of-stock", "unavailable"].includes(normalized)) {
    return "out_of_stock";
  }

  if (["partial", "partially_available"].includes(normalized)) {
    return "partial";
  }

  if (["alternative_available", "alternative", "substitute"].includes(normalized)) {
    return "alternative_available";
  }

  return "in_stock";
}

function stockNoteForDecision(stockDecision) {
  switch (stockDecision) {
    case "source_from_hub":
      return "Hết hàng tại cửa hàng, BOT điều phối từ hub và chờ timer bổ sung.";
    case "reserve_partial":
      return "Còn một phần tồn kho, BOT giữ hàng và yêu cầu bổ sung phần còn lại.";
    case "suggest_alternative":
      return "BOT gợi ý sản phẩm thay thế từ danh mục OTC tương đương.";
    default:
      return "Đủ tồn kho tại cửa hàng, BOT giữ hàng để tiếp tục xử lý.";
  }
}

function buildStockAssessment({
  orderId,
  requestedStockStatus,
  orderPriority
}) {
  const priority = normalizePriority(orderPriority);
  const stockStatus = normalizeStockStatus(requestedStockStatus);

  const decisionByStatus = {
    in_stock: "reserve_now",
    partial: "reserve_partial",
    alternative_available: "suggest_alternative",
    out_of_stock: "source_from_hub"
  };

  const stockDecision = decisionByStatus[stockStatus] || "reserve_now";
  const restockEtaMinutes =
    stockDecision === "source_from_hub"
      ? priority === "URGENT"
        ? 30
        : 90
      : stockDecision === "reserve_partial"
        ? 20
        : 0;

  return {
    orderId: orderId || "UNKNOWN",
    stockStatus,
    stockDecision,
    restockEtaMinutes,
    sourcingLocation:
      stockDecision === "source_from_hub"
        ? "central_hub"
        : stockDecision === "suggest_alternative"
          ? "alternative_catalog"
          : "store_inventory",
    inventoryHoldType: priority === "URGENT" ? "priority_hold" : "standard_hold",
    stockNote: stockNoteForDecision(stockDecision)
  };
}

function buildReservationPayload({
  orderId,
  stockDecision,
  stockStatus,
  orderPriority
}) {
  const priority = normalizePriority(orderPriority);
  const idPart = compactIdPart(orderId, "ORDER");

  if (stockDecision === "source_from_hub") {
    return {
      stockStatus,
      stockDecision,
      reservationId: `RSV-${idPart}`,
      allocationStatus: "allocated_from_hub",
      allocationMode: "hub_transfer",
      warehouseCode: "HUB-HCM-01",
      escalationLevel: priority === "URGENT" ? "high" : "medium",
      reservationNote: "Đã tạo yêu cầu điều phối từ hub trung tâm."
    };
  }

  if (stockDecision === "reserve_partial") {
    return {
      stockStatus,
      stockDecision,
      reservationId: `RSV-${idPart}`,
      allocationStatus: "partial_reserved",
      allocationMode: "split_allocation",
      warehouseCode: "STORE-HCM-OTC",
      escalationLevel: "medium",
      reservationNote: "Đã giữ phần tồn kho hiện có và chờ bổ sung phần còn lại."
    };
  }

  if (stockDecision === "suggest_alternative") {
    return {
      stockStatus,
      stockDecision,
      reservationId: `RSV-${idPart}`,
      allocationStatus: "alternative_reserved",
      allocationMode: "alternative_sku",
      warehouseCode: "STORE-HCM-ALT",
      escalationLevel: "medium",
      reservationNote: "Đã giữ một sản phẩm thay thế theo tư vấn dược sĩ."
    };
  }

  return {
    stockStatus,
    stockDecision,
    reservationId: `RSV-${idPart}`,
    allocationStatus: "reserved_local",
    allocationMode: "store_hold",
    warehouseCode: "STORE-HCM-01",
    escalationLevel: priority === "URGENT" ? "medium" : "low",
    reservationNote: "Đã giữ hàng tại cửa hàng để soạn đơn."
  };
}

function normalizeFulfillmentType(value) {
  return ["pickup", "store_pickup", "collect"].includes(normalizeToken(value))
    ? "pickup"
    : "delivery";
}

function buildFulfillmentPlan({
  orderId,
  fulfillmentType,
  orderPriority,
  stockDecision
}) {
  const priority = normalizePriority(orderPriority);
  const normalizedType = normalizeFulfillmentType(fulfillmentType);
  const urgent = priority === "URGENT";

  if (normalizedType === "pickup") {
    return {
      orderId: orderId || "UNKNOWN",
      fulfillmentType: "pickup",
      serviceLevel: urgent ? "priority_pickup" : "scheduled_pickup",
      deliveryProvider: "Long Châu Counter",
      packingLane: urgent ? "priority_pickup_lane" : "store_pickup_lane",
      promisedWindow: urgent ? "30 phút" : "2 giờ",
      requiresColdChain: false,
      stockDecision,
      notificationScenario: "delivery_created"
    };
  }

  return {
    orderId: orderId || "UNKNOWN",
    fulfillmentType: "delivery",
    serviceLevel: urgent ? "same_day" : "standard_4h",
    deliveryProvider: urgent ? "GrabExpress OTC" : "Long Châu Delivery",
    packingLane: urgent ? "priority_otc_lane" : "standard_otc_lane",
    promisedWindow: urgent ? "2 giờ" : "4 giờ",
    requiresColdChain: false,
    stockDecision,
    notificationScenario: "delivery_created"
  };
}

function buildDeliveryPayload({
  orderId,
  fulfillmentType,
  deliveryProvider,
  serviceLevel
}) {
  const normalizedType = normalizeFulfillmentType(fulfillmentType);
  const idPart = compactIdPart(orderId, "ORDER");

  if (normalizedType === "pickup") {
    return {
      fulfillmentType: "pickup",
      deliveryProvider: deliveryProvider || "Long Châu Counter",
      serviceLevel: serviceLevel || "scheduled_pickup",
      pickupCode: `PICK-${idPart}`,
      deliveryStatus: "pickup_ready",
      deliveryNote: "Đã tạo mã nhận tại nhà thuốc và gửi thông báo cho khách."
    };
  }

  return {
    fulfillmentType: "delivery",
    deliveryProvider: deliveryProvider || "Long Châu Delivery",
    serviceLevel: serviceLevel || "standard_4h",
    shipmentId: `SHIP-${idPart}`,
    deliveryStatus: "created",
    deliveryNote: "Đã tạo yêu cầu giao hàng và lên SLA giao OTC."
  };
}

function normalizeTicketType(value, deliveryResult) {
  const current = normalizeToken(value);
  if (current) {
    return current;
  }

  return ["failed", "refused", "cancelled"].includes(normalizeToken(deliveryResult))
    ? "delivery_failed"
    : "after_sales_follow_up";
}

function buildAfterSalesPayload({
  orderId,
  deliveryResult,
  orderPriority,
  ticketType
}) {
  const priority = normalizePriority(orderPriority);
  const normalizedTicketType = normalizeTicketType(ticketType, deliveryResult);
  const refused = normalizeToken(deliveryResult) === "refused";
  const high = priority === "URGENT" || refused;

  return {
    afterSalesTicketId: `CSKH-${compactIdPart(orderId, "ORDER")}`,
    afterSalesStatus: "opened",
    ticketType: normalizedTicketType,
    escalationLevel: high ? "high" : "medium",
    followUpAction: high ? "pharmacist_callback" : "contact_customer",
    compensationType: high ? "voucher_30k" : "free_redelivery",
    notificationScenario: "after_sales_follow_up"
  };
}

function buildNotificationPayload({
  orderId,
  customerName,
  customerEmail,
  phone,
  notificationScenario,
  fulfillmentType,
  shipmentId,
  pickupCode,
  serviceLevel,
  aiRiskLevel,
  aiSummary,
  aiCustomerAdvice,
  afterSalesTicketId,
  deliveryResult
}) {
  const recipientEmail = String(customerEmail || "").trim();
  const recipientPhone = String(phone || "").trim();
  const notificationChannel = recipientEmail ? "email" : "sms";
  const notificationRecipient = recipientEmail || recipientPhone || "unknown";
  const name = customerName || "Quý khách";
  const type = normalizeToken(notificationScenario);

  if (type === "after_sales_follow_up") {
    return {
      notificationScenario: "after_sales_follow_up",
      notificationChannel,
      notificationRecipient,
      notificationTemplate: "after-sales-follow-up",
      notificationSubject: `[Long Châu] Hỗ trợ sau bán cho đơn ${orderId}`,
      notificationBodyText:
        `Xin chào ${name}, chúng tôi đã mở ticket ${afterSalesTicketId} ` +
        `để xử lý sự cố giao hàng (${String(deliveryResult || "").toUpperCase()}).` +
        (aiSummary ? ` Ghi chú AI: ${aiSummary}` : "") +
        (aiCustomerAdvice ? ` Hướng dẫn tiếp theo: ${aiCustomerAdvice}` : ""),
      notificationPreviewText: "Thông báo hỗ trợ sau bán đã được tạo.",
      notificationTrackingId: `MAIL-${compactIdPart(orderId, "ORDER")}-AS`
    };
  }

  const isPickup = normalizeFulfillmentType(fulfillmentType) === "pickup";
  const code = isPickup ? pickupCode : shipmentId;

  return {
    notificationScenario: "delivery_created",
    notificationChannel,
    notificationRecipient,
    notificationTemplate: "order-confirmation",
    notificationSubject: `[Long Châu] Xác nhận đơn OTC ${orderId}`,
    notificationBodyText:
      `Xin chào ${name}, đơn OTC ${orderId} đã được xử lý. ` +
      `${isPickup ? "Mã nhận hàng" : "Mã giao hàng"}: ${code}. SLA: ${serviceLevel}.` +
      (aiRiskLevel ? ` Mức sàng lọc AI: ${String(aiRiskLevel).toUpperCase()}.` : "") +
      (aiSummary ? ` Tóm tắt AI: ${aiSummary}` : "") +
      (aiCustomerAdvice ? ` Lưu ý từ AI agent: ${aiCustomerAdvice}` : ""),
    notificationPreviewText: "Thông báo xác nhận đơn OTC đã sẵn sàng.",
    notificationTrackingId: `MAIL-${compactIdPart(orderId, "ORDER")}-CF`
  };
}

module.exports = {
  buildAfterSalesPayload,
  buildDeliveryPayload,
  buildFulfillmentPlan,
  buildNotificationPayload,
  buildReservationPayload,
  buildStockAssessment,
  compactIdPart,
  normalizeFulfillmentType,
  normalizePriority,
  normalizeStockStatus
};
