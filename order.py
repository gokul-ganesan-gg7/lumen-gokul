"""Sample sales orders, purchase orders, and invoices for office supplies."""


PRODUCTS = {
    "LAP-14": {"name": "Business Laptop 14-inch", "category": "Computers"},
    "MON-24": {"name": "LED Monitor 24-inch", "category": "Computers"},
    "DESK-01": {"name": "Desktop Computer", "category": "Computers"},
    "KEY-USB": {"name": "USB Keyboard", "category": "Computer Accessories"},
    "PAPER-A4": {"name": "A4 Copy Paper (ream)", "category": "Stationery"},
    "NOTE-A5": {"name": "A5 Notebook", "category": "Stationery"},
    "PEN-BLU": {"name": "Blue Ballpoint Pen (box)", "category": "Stationery"},
}

SALES_ORDERS = [
    {
        "id": "SO-2026-001",
        "customer": "Northstar Consulting",
        "date": "2026-11-04",
        "items": [
            {"sku": "LAP-14", "quantity": 2, "unit_price": 95000},
            {"sku": "MON-24", "quantity": 2, "unit_price": 18000},
            {"sku": "NOTE-A5", "quantity": 10, "unit_price": 250},
        ],
    },
    {
        "id": "SO-2026-002",
        "customer": "Greenfield Public School",
        "date": "2026-11-10",
        "items": [
            {"sku": "DESK-01", "quantity": 5, "unit_price": 78000},
            {"sku": "KEY-USB", "quantity": 5, "unit_price": 1500},
            {"sku": "PEN-BLU", "quantity": 12, "unit_price": 120},
        ],
    },
    {
        "id": "SO-2026-003",
        "customer": "Summit Design Studio",
        "date": "2026-11-18",
        "items": [
            {"sku": "LAP-14", "quantity": 1, "unit_price": 95000},
            {"sku": "PAPER-A4", "quantity": 30, "unit_price": 450},
            {"sku": "NOTE-A5", "quantity": 25, "unit_price": 220},
            {"sku": "PEN-BLU", "quantity": 20, "unit_price": 110},
        ],
    },
]

PURCHASE_ORDERS = [
    {
        "id": "PO-2026-041",
        "sales_order_id": "SO-2026-001",
        "supplier": "Apex Technology Supplies",
        "date": "2026-11-03",
        "items": [
            {"sku": "LAP-14", "quantity": 2, "unit_cost": 79000},
            {"sku": "MON-24", "quantity": 2, "unit_cost": 14000},
            {"sku": "NOTE-A5", "quantity": 10, "unit_cost": 120},
        ],
    },
    {
        "id": "PO-2026-046",
        "sales_order_id": "SO-2026-002",
        "supplier": "Metro Office and IT",
        "date": "2026-11-09",
        "items": [
            {"sku": "DESK-01", "quantity": 5, "unit_cost": 65000},
            {"sku": "KEY-USB", "quantity": 5, "unit_cost": 900},
            {"sku": "PEN-BLU", "quantity": 12, "unit_cost": 80},
        ],
    },
    {
        "id": "PO-2026-052",
        "sales_order_id": "SO-2026-003",
        "supplier": "Citywide Stationers",
        "date": "2026-11-17",
        "items": [
            {"sku": "LAP-14", "quantity": 1, "unit_cost": 79000},
            {"sku": "PAPER-A4", "quantity": 30, "unit_cost": 320},
            {"sku": "NOTE-A5", "quantity": 25, "unit_cost": 120},
            {"sku": "PEN-BLU", "quantity": 20, "unit_cost": 80},
        ],
    },
]

INVOICES = [
    {
        "id": "INV-2026-101",
        "sales_order_id": "SO-2026-001",
        "date": "2026-11-05",
        "due_date": "2026-12-05",
        "paid": 100000,
        "status": "Partially Paid",
    },
    {
        "id": "INV-2026-102",
        "sales_order_id": "SO-2026-002",
        "date": "2026-11-11",
        "due_date": "2026-12-11",
        "paid": 0,
        "status": "Unpaid",
    },
    {
        "id": "INV-2026-103",
        "sales_order_id": "SO-2026-003",
        "date": "2026-11-19",
        "due_date": "2026-12-19",
        "paid": 50000,
        "status": "Partially Paid",
    },
]


def format_inr(amount):
    return f"INR {amount:,.2f}"


def line_total(item, price_key):
    return item["quantity"] * item[price_key]


def sales_order_total(order):
    return sum(line_total(item, "unit_price") for item in order["items"])


def print_sales_order(order):
    print(f"\nSales Order: {order['id']}  |  Date: {order['date']}")
    print(f"Customer: {order['customer']}")
    for item in order["items"]:
        product = PRODUCTS[item["sku"]]
        print(
            f"  {item['sku']} - {product['name']} ({product['category']})"
            f" | Qty {item['quantity']} x {format_inr(item['unit_price'])}"
            f" = {format_inr(line_total(item, 'unit_price'))}"
        )
    print(f"  Sales order total: {format_inr(sales_order_total(order))}")


def print_related_purchase_orders(sales_order_id):
    for order in PURCHASE_ORDERS:
        if order["sales_order_id"] != sales_order_id:
            continue
        total = sum(line_total(item, "unit_cost") for item in order["items"])
        print(
            f"  Purchase Order: {order['id']} | {order['date']}"
            f" | Supplier: {order['supplier']}"
        )
        for item in order["items"]:
            product = PRODUCTS[item["sku"]]
            print(
                f"    {item['sku']} - {product['name']}"
                f" | Qty {item['quantity']} x {format_inr(item['unit_cost'])}"
                f" = {format_inr(line_total(item, 'unit_cost'))}"
            )
        print(f"    Purchase order total: {format_inr(total)}")


def print_related_invoice(sales_order):
    for invoice in INVOICES:
        if invoice["sales_order_id"] != sales_order["id"]:
            continue
        total = sales_order_total(sales_order)
        balance = total - invoice["paid"]
        print(
            f"  Invoice: {invoice['id']} | Date: {invoice['date']}"
            f" | Due: {invoice['due_date']}"
        )
        print(
            f"    Status: {invoice['status']} | Amount: {format_inr(total)}"
            f" | Paid: {format_inr(invoice['paid'])}"
            f" | Balance: {format_inr(balance)}"
        )


def main():
    print("=" * 76)
    print("SAMPLE CUSTOMER ORDERS - COMPUTERS AND STATIONERY")
    print("=" * 76)

    for sales_order in SALES_ORDERS:
        print_sales_order(sales_order)
        print_related_purchase_orders(sales_order["id"])
        print_related_invoice(sales_order)

    print("\n" + "=" * 76)
    print(f"Sales orders: {len(SALES_ORDERS)}")
    print(f"Purchase orders: {len(PURCHASE_ORDERS)}")
    print(f"Invoices: {len(INVOICES)}")
    print(
        "Total invoiced: "
        + format_inr(sum(sales_order_total(order) for order in SALES_ORDERS))
    )


if __name__ == "__main__":
    main()
