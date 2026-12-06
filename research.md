# Research: Smart Inventory – Product Restocking Recommendation System

## 1. Problem Statement

Small grocery shops often manage their inventory manually. Shop owners may find it difficult to track the stock of every product, identify products that are running low, and decide how much stock they should reorder.

This can lead to two common problems:

- **Stockouts:** Customers cannot purchase products because they are unavailable.
- **Overstocking:** Shops purchase more products than required, which can increase storage costs and cause products to expire or remain unsold.

## 2. Why This Problem Matters

Maintaining the right amount of inventory is important for small businesses. Shop owners need a simple way to monitor product quantities and identify which products require replenishment.

A basic inventory system can help by storing product information, tracking available stock, and highlighting products that reach their minimum stock level.

## 3. Existing Solutions

Many inventory management applications provide features such as:

- Product and stock management.
- Low-stock alerts.
- Sales and purchase tracking.
- Inventory reports.
- Reorder-level management.

However, some small shop owners may find advanced inventory systems difficult to use or unnecessary for their daily requirements.

## 4. Proposed Solution

I developed **Smart Inventory – Product Restocking Recommendation System**, a Python desktop application that helps shop owners monitor their stock and identify products that may need restocking.

The application provides:

- Product management (add, update, delete, and view products).
- Stock quantity tracking.
- Minimum stock level monitoring.
- Low-stock identification.
- Restocking recommendations.
- Suggested replenishment quantities.
- Estimated restocking costs.

The system uses Python for application development and MySQL for storing product information.

## 5. How the Recommendation Works

The application compares the current stock quantity with the product's minimum stock level.

For example:

- Product: Rice
- Current stock: 5 units
- Minimum stock: 10 units
- Ideal stock: 30 units

Since the current stock is below the minimum stock level, the system recommends restocking.

Suggested quantity = Ideal stock − Current stock

Suggested quantity = 30 − 5 = 25 units

## 6. Project Limitations

- Recommendations depend on the product information entered into the system.
- The current recommendation logic uses stock levels and does not automatically predict future demand.
- Accurate recommendations require regular stock updates.
- Sample data used during development should not be treated as verified shop data.

## 7. Research Sources

1. **Oracle – Inventory Management:** https://www.oracle.com/scm/inventory-management/  
   Research inventory management concepts and why businesses track stock.

2. **Shopify – Inventory Management:** https://www.shopify.com/retail/inventory-management  
   Research inventory tracking and common inventory management challenges.

