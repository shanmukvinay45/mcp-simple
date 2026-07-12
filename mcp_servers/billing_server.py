from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Billing")

INVOICES = {
    8821: {"invoice_id": "INV-8821", "order_id": 8821, "amount": 79.99, "status": "paid"},
    5500: {"invoice_id": "INV-5500", "order_id": 5500, "amount": 12.50, "status": "pending"},
}

CUSTOMER_BILLING = {
    42: {"customer_id": 42, "payment_status": "active", "last_payment": "2026-07-01"},
    17: {"customer_id": 17, "payment_status": "past_due", "last_payment": "2026-05-20"},
}


@mcp.tool()
def get_invoice(order_id: int) -> str:
    """Get invoice details for a specific order_id."""
    invoice = INVOICES.get(order_id)
    if not invoice:
        return f"No invoice found for order {order_id}"
    return (
        f"Invoice {invoice['invoice_id']} for order {order_id}: "
        f"amount=${invoice['amount']}, status={invoice['status']}"
    )


@mcp.tool()
def get_payment_status(customer_id: int) -> str:
    """Get payment status for a customer using customer_id (not order_id)."""
    billing = CUSTOMER_BILLING.get(customer_id)
    if not billing:
        return f"No billing record found for customer {customer_id}"
    return (
        f"Customer {customer_id} payment status: {billing['payment_status']} "
        f"(last payment: {billing['last_payment']})"
    )


if __name__ == "__main__":
    mcp.run()
