# Lumen Gokul

This repository contains small order-management examples in Python and
TypeScript/JavaScript.

## Examples

- `order.py` prints sample sales orders with their related purchase orders and
  invoices.
- `order_status.ts` defines order statuses and sample orders, and exports
  `getOrdersByStatus` and `processingOrders`.
- `order_status.js` is the runnable JavaScript version of the order-status
  example.

## Requirements

- Python 3 for `order.py`.
- Node.js and npm for the JavaScript and TypeScript examples.
- The TypeScript compiler (`tsc`) to type-check `order_status.ts`.

## Run the examples

Run the Python and JavaScript examples from the repository root:

```sh
python order.py
node order_status.js
```

Type-check the TypeScript source:

```sh
tsc --noEmit --target ES2020 --module ES2020 order_status.ts
```

To run the TypeScript source directly, use `tsx` through npm:

```sh
npx --yes tsx order_status.ts
```
