from pydantic import BaseModel, Field
from typing import Literal

class TicketAnalysis(BaseModel):
    summary: str = Field(description="Short summary of the issue")
    global_intent: Literal[
        "order",
        "payment",
        "refund",
        "delivery",
        "bug",
        "return",
        "info",
        "other"
    ] = Field(description="General detected support issue category")

    problem: Literal[
        "order_status",
        "order_not_found",
        "order_cancellation",
        "order_duplicate",
        "payment_issue",
        "payment_failed",
        "payment_double",
        "payment_invoice_request",
        "payment_price_issue",
        "payment_promo_invalid",
        "refund_request",
        "refund_delay",
        "delivery_delay",
        "delivery_wrong_address",
        "delivery_tracking_issue",
        "delivery_package_lost",
        "delivery_damaged_package",
        "delivery_missing_item",
        "delivery_wrong_item",
        "delivery_product_defect",
        "return_request",
        "return_status",
        "return_exchange",
        "info_product",
        "info_stock_issue",
        "info_restock_request",
        "bug_checkout_issue",
        "bug_cart_issue",
        "bug_website",
        "bug_login_issue",
        "bug_password_reset",
        "bug_account_issue",
        "bug_subscription_issue",
        "bug_loyalty_program",
        "other_complaint",
    ] = Field(description="The specific detected support issue category")

    priority: Literal["not_urgent", "urgent"] = Field(description="Priority of the problem")
    client_mood: Literal["angry_customer", "frustrated_customer", "calm_customer"] = Field(description="Customers mood")
    hidden_dissatisfaction: Literal["yes", "no"] = Field(description="Yes if the customer sounds polite but shows indirect signs of dissatisfaction")
    recommended_action: str = Field(description="Best next step")
    draft_reply: str = Field(description="Reply draft for support agent")