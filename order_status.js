export var OrderStatus;
(function (OrderStatus) {
    OrderStatus["Pending"] = "Pending";
    OrderStatus["Processing"] = "Processing";
    OrderStatus["Shipped"] = "Shipped";
    OrderStatus["Delivered"] = "Delivered";
    OrderStatus["Cancelled"] = "Cancelled";
})(OrderStatus || (OrderStatus = {}));
export const orders = [
    { id: 1001, customerName: "Gokul", status: OrderStatus.Processing },
    { id: 1002, customerName: "Anita", status: OrderStatus.Shipped },
    { id: 1003, customerName: "Rahul", status: OrderStatus.Pending },
    { id: 1004, customerName: "Priya", status: OrderStatus.Delivered },
    { id: 1005, customerName: "Arjun", status: OrderStatus.Cancelled },
    { id: 1006, customerName: "Meera", status: OrderStatus.Processing },
    { id: 1007, customerName: "Vijay", status: OrderStatus.Delivered },
];
export function getOrdersByStatus(status) {
    return orders.filter((order) => order.status === status);
}
export const processingOrders = getOrdersByStatus(OrderStatus.Processing);
console.log("Processing orders:", processingOrders);
