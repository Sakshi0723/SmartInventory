# Smart Inventory – Product Restocking Recommendation System

## 1. Project Overview

Smart Inventory is a Python desktop application developed to help small shop owners manage product inventory and identify products that need restocking.

The application uses current stock, minimum stock, and ideal stock quantities to generate restocking recommendations.

## 2. Problem Statement

Small shops often manage their inventory manually. This can make it difficult to identify products that are running low or completely out of stock.

Smart Inventory provides a simple way to manage product records, monitor stock levels, and calculate suggested restocking quantities.

## 3. Technologies Used

- Python
- Tkinter – Desktop graphical user interface
- MySQL – Database management
- mysql-connector-python – Python and MySQL connectivity
- Visual Studio Code – Development environment

## 4. Main Features

### Dashboard
- Displays total products.
- Displays total stock units.
- Shows low-stock products.
- Shows out-of-stock products.
- Displays recently added products.

### Product Management
- Add new products.
- Edit existing products.
- Delete products.
- Search products by name or category.
- View product details.

### Inventory Overview
- Displays all available products.
- Shows current stock, minimum stock, and ideal stock.

### Smart Restocking Recommendations
- Identifies out-of-stock products.
- Identifies very-low-stock products.
- Identifies low-stock products.
- Assigns Critical, High, and Medium priorities.
- Calculates suggested purchase quantities.
- Calculates estimated purchase costs.
- Displays total estimated purchase cost.

### Reports
- Total number of products.
- Total stock quantity.
- Low-stock product count.
- Out-of-stock product count.
- Estimated inventory value.

## 5. Restocking Recommendation Logic

The application compares each product's current stock with its minimum stock level.

The priority rules are:

| Condition | Stock Status | Priority |
|---|---|---|
| Stock = 0 | Out of Stock | Critical |
| Stock is greater than 0 and less than or equal to 50% of minimum stock | Very Low Stock | High |
| Stock is greater than 50% and less than or equal to minimum stock | Low Stock | Medium |
| Stock is greater than minimum stock | Sufficient | Normal |

### Suggested Restocking Quantity

Suggested Quantity = Ideal Stock − Current Stock

### Estimated Purchase Cost

Estimated Cost = Suggested Quantity × Product Price

### Example

| Detail | Value |
|---|---:|
| Product | Rice |
| Current Stock | 5 |
| Minimum Stock | 10 |
| Ideal Stock | 30 |
| Price per Unit | ₹60 |
| Suggested Quantity | 25 |
| Estimated Cost | ₹1,500 |

## 6. Database Details

Database Name: `smart_inventory`

Table Name: `products`

The products table contains:

- `id` – Product ID
- `name` – Product name
- `category` – Product category
- `price` – Product price
- `stock` – Current stock quantity
- `minimum_stock` – Minimum stock level
- `ideal_stock` – Desired stock quantity
- `created_at` – Record creation timestamp

## 7. Project Structure

```text
SmartInventory/
│
├── venv/
├── main.py
├── database.py
├── test_db.py
├── requirements.txt
├── README.md
├── research.md
├── fieldwork.md
├── reflection.md
```

## 8. Installation and Execution

### Step 1: Clone or download the project

Open the project folder in Visual Studio Code.

### Step 2: Create and activate a virtual environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure MySQL

- Start your MySQL server.
- Create the `smart_inventory` database.
- Create the required `products` table.
- Configure the MySQL connection details in `database.py`.

### Step 5: Run the application

```bash
python main.py
```
C:\SmartInventory\20261206-0932-12.1015529.mp4
## 9. Testing

The application can be tested by performing these operations:

1. Verify the database connection using `test_db.py`.
2. Add a new product.
3. Update product information and stock.
4. Search for a product.
5. Delete a product.
6. Check the inventory overview.
7. Verify stock priority and suggested purchase quantities.
8. Verify estimated purchase costs.
9. Check the inventory reports.

## 10. Limitations

- Recommendations depend on manually entered stock information.
- The system does not currently predict future product demand.
- Sales history is not currently used for recommendations.
- Stock information must be updated regularly.

## 11. Future Improvements

- Add sales tracking.
- Introduce demand forecasting.
- Add automatic low-stock notifications.
- Add inventory data export.
- Improve recommendation accuracy using historical data.

## 12. Data Disclaimer

Stock levels and market prices shown are indicative estimates collected during field research and benchmarked against current local rates. Actual wholesale prices and stock availability may vary by supplier and region.

## 13. Conclusion

Smart Inventory provides a simple desktop-based solution for product management and stock monitoring. Its restocking recommendation feature helps identify products that may require replenishment and estimates the associated purchase cost.
