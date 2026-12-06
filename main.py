import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection

def get_all_products():
    connection = get_connection()
    if connection is None:
        return []

    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM products ORDER BY id DESC")
        return cursor.fetchall()
    except Exception as error:
        messagebox.showerror("Database Error", str(error))
        return []
    finally:
        if cursor:
            cursor.close()
        connection.close()


def add_product_db(name, category, price, stock, minimum, ideal):
    connection = get_connection()
    if connection is None:
        return False

    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO products
            (name, category, price, stock, minimum_stock, ideal_stock)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (name, category, price, stock, minimum, ideal)
        )
        connection.commit()
        return True
    except Exception as error:
        messagebox.showerror("Database Error", str(error))
        return False
    finally:
        if cursor:
            cursor.close()
        connection.close()


def update_product_db(product_id, name, category, price, stock, minimum, ideal):
    connection = get_connection()
    if connection is None:
        return False

    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE products
            SET name=%s, category=%s, price=%s, stock=%s,
                minimum_stock=%s, ideal_stock=%s
            WHERE id=%s
            """,
            (name, category, price, stock, minimum, ideal, product_id)
        )
        connection.commit()
        return cursor.rowcount >= 0
    except Exception as error:
        messagebox.showerror("Database Error", str(error))
        return False
    finally:
        if cursor:
            cursor.close()
        connection.close()


def delete_product_db(product_id):
    connection = get_connection()
    if connection is None:
        return False

    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM products WHERE id=%s", (product_id,))
        connection.commit()
        return cursor.rowcount > 0
    except Exception as error:
        messagebox.showerror("Database Error", str(error))
        return False
    finally:
        if cursor:
            cursor.close()
        connection.close()

class SmartInventory:

    def __init__(self, root):
        self.root = root
        self.root.title("Smart Inventory - Restocking Recommendation System")
        self.root.geometry("1250x750")
        self.root.minsize(1000, 620)
        self.root.configure(bg="#f4f6f9")

        self.product_table = None
        self.search_entry = None

        self.configure_styles()
        self.create_layout()
        self.show_dashboard()


    def configure_styles(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Arial", 10),
            background="white",
            fieldbackground="white"
        )
        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold"),
            padding=8
        )
        style.map(
            "Treeview",
            background=[("selected", "#d6eaf8")],
            foreground=[("selected", "#202c3b")]
        )

    def create_layout(self):
        self.sidebar = tk.Frame(self.root, bg="#202c3b", width=235)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="SMART\nINVENTORY",
            bg="#202c3b",
            fg="white",
            font=("Arial", 19, "bold"),
            justify="left"
        ).pack(anchor="w", padx=22, pady=(28, 35))

        navigation = [
            ("Dashboard", self.show_dashboard),
            ("Product Management", self.show_products),
            ("Inventory Overview", self.show_inventory),
            ("Restocking Recommendations", self.show_restocking),
            ("Reports", self.show_reports)
        ]

        for label, command in navigation:
            tk.Button(
                self.sidebar,
                text=label,
                command=command,
                bg="#34465e",
                fg="white",
                activebackground="#526b8a",
                activeforeground="white",
                font=("Arial", 10, "bold"),
                relief="flat",
                anchor="w",
                padx=15,
                pady=13,
                cursor="hand2"
            ).pack(fill="x", padx=12, pady=5)

        self.content = tk.Frame(self.root, bg="#f4f6f9")
        self.content.pack(side="right", fill="both", expand=True)

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

        self.product_table = None
        self.search_entry = None

    def create_heading(self, title, subtitle=None):
        header = tk.Frame(self.content, bg="#f4f6f9")
        header.pack(fill="x", padx=30, pady=(25, 15))

        tk.Label(
            header,
            text=title,
            font=("Arial", 23, "bold"),
            bg="#f4f6f9",
            fg="#202c3b"
        ).pack(anchor="w")

        if subtitle:
            tk.Label(
                header,
                text=subtitle,
                font=("Arial", 10),
                bg="#f4f6f9",
                fg="#667085"
            ).pack(anchor="w", pady=(5, 0))

    def create_summary_card(self, parent, title, value):
        card = tk.Frame(
            parent,
            bg="white",
            padx=18,
            pady=18,
            highlightbackground="#e0e4e8",
            highlightthickness=1
        )
        card.pack(side="left", fill="both", expand=True, padx=7)

        tk.Label(
            card,
            text=title,
            font=("Arial", 10),
            bg="white",
            fg="#667085"
        ).pack(anchor="w")

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#2878c8"
        ).pack(anchor="w", pady=(8, 0))


    def create_product_table(self, products, parent):
        columns = (
            "id", "name", "category", "price",
            "stock", "minimum_stock", "ideal_stock"
        )

        frame = tk.Frame(parent, bg="white")
        frame.pack(fill="both", expand=True, padx=25, pady=10)

        table = ttk.Treeview(frame, columns=columns, show="headings")

        headings = {
            "id": "ID",
            "name": "Product Name",
            "category": "Category",
            "price": "Price (₹)",
            "stock": "Current Stock",
            "minimum_stock": "Minimum Stock",
            "ideal_stock": "Ideal Stock"
        }

        widths = {
            "id": 55,
            "name": 190,
            "category": 130,
            "price": 100,
            "stock": 110,
            "minimum_stock": 115,
            "ideal_stock": 105
        }

        for column in columns:
            table.heading(column, text=headings[column])
            table.column(column, width=widths[column], anchor="center")

        scrollbar_y = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        scrollbar_x = ttk.Scrollbar(frame, orient="horizontal", command=table.xview)
        table.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        table.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)

        self.insert_products_into_table(table, products)
        return table

    @staticmethod
    def insert_products_into_table(table, products):

     for item in table.get_children():
        table.delete(item)

     for serial_no, product in enumerate(products, start=1):

        table.insert(
            "",
            "end",
            iid=str(product["id"]),
            values=(
                serial_no,
                product["name"],
                product["category"],
                f'{float(product["price"]):.2f}',
                product["stock"],
                product["minimum_stock"],
                product["ideal_stock"]
            )
        )

    def show_dashboard(self):
        self.clear_content()
        self.create_heading(
            "Dashboard",
            "Overview of your products and current inventory."
        )

        products = get_all_products()
        total_products = len(products)
        total_stock = sum(int(p["stock"]) for p in products)
        low_stock = sum(
            1 for p in products
            if 0 < int(p["stock"]) <= int(p["minimum_stock"])
        )
        out_of_stock = sum(1 for p in products if int(p["stock"]) == 0)

        cards = tk.Frame(self.content, bg="#f4f6f9")
        cards.pack(fill="x", padx=20, pady=10)

        self.create_summary_card(cards, "Total Products", total_products)
        self.create_summary_card(cards, "Total Stock Units", total_stock)
        self.create_summary_card(cards, "Low Stock Products", low_stock)
        self.create_summary_card(cards, "Out of Stock", out_of_stock)

        tk.Label(
            self.content,
            text="Recently Added Products",
            font=("Arial", 15, "bold"),
            bg="#f4f6f9",
            fg="#202c3b"
        ).pack(anchor="w", padx=30, pady=(25, 5))

        self.create_product_table(products[:5], self.content)

    def show_products(self):
        self.clear_content()
        self.create_heading(
            "Product Management",
            "Add, update, delete, and search products."
        )

        action_frame = tk.Frame(self.content, bg="#f4f6f9")
        action_frame.pack(fill="x", padx=25, pady=5)

        tk.Button(
            action_frame, text="Add Product",
            command=self.add_product,
            bg="#198754", fg="white",
            font=("Arial", 10, "bold"),
            padx=14, pady=9, relief="flat"
        ).pack(side="left", padx=5)

        tk.Button(
            action_frame, text="Edit Selected",
            command=self.edit_product,
            bg="#2878c8", fg="white",
            font=("Arial", 10, "bold"),
            padx=14, pady=9, relief="flat"
        ).pack(side="left", padx=5)

        tk.Button(
            action_frame, text="Delete Selected",
            command=self.delete_product,
            bg="#dc3545", fg="white",
            font=("Arial", 10, "bold"),
            padx=14, pady=9, relief="flat"
        ).pack(side="left", padx=5)

        search_frame = tk.Frame(self.content, bg="#f4f6f9")
        search_frame.pack(fill="x", padx=30, pady=12)

        tk.Label(
            search_frame, text="Search product:",
            bg="#f4f6f9", font=("Arial", 10)
        ).pack(side="left")

        self.search_entry = tk.Entry(search_frame, font=("Arial", 10), width=28)
        self.search_entry.pack(side="left", padx=8)
        self.search_entry.bind("<Return>", lambda event: self.search_products())

        tk.Button(
            search_frame, text="Search",
            command=self.search_products,
            bg="#34465e", fg="white",
            padx=12, pady=5, relief="flat"
        ).pack(side="left", padx=3)

        tk.Button(
            search_frame, text="Show All",
            command=self.refresh_products,
            bg="#6c757d", fg="white",
            padx=12, pady=5, relief="flat"
        ).pack(side="left", padx=3)

        self.product_table = self.create_product_table(
            get_all_products(), self.content
        )

    def refresh_products(self):
        if self.product_table:
            self.insert_products_into_table(
                self.product_table, get_all_products()
            )
        if self.search_entry:
            self.search_entry.delete(0, tk.END)

    def search_products(self):
        if not self.product_table or not self.search_entry:
            return

        keyword = self.search_entry.get().strip().lower()
        products = get_all_products()

        filtered = [
            p for p in products
            if keyword in str(p["name"]).lower()
            or keyword in str(p["category"]).lower()
        ]

        self.insert_products_into_table(self.product_table, filtered)

        if not filtered:
            messagebox.showinfo(
                "Search Result",
                "No matching products were found."
            )

    def add_product(self):
        self.product_form("Add Product")

    def edit_product(self):
        if not self.product_table:
            return

        selected = self.product_table.selection()
        if not selected:
            messagebox.showwarning(
                "Select Product",
                "Please select a product from the table first."
            )
            return

        database_id = selected[0]
        values = self.product_table.item(selected[0], "values")
        self.product_form("Edit Product", values, database_id)

    def product_form(self, title, values=None, database_id=None):
        window = tk.Toplevel(self.root)
        window.title(title)
        window.geometry("440x570")
        window.resizable(False, False)
        window.configure(bg="white")
        window.transient(self.root)
        window.grab_set()

        tk.Label(
            window, text=title,
            font=("Arial", 18, "bold"),
            bg="white", fg="#202c3b"
        ).pack(pady=(20, 15))

        field_names = [
            "Product Name",
            "Category",
            "Price",
            "Current Stock",
            "Minimum Stock",
            "Ideal Stock"
        ]

        entries = {}

        form = tk.Frame(window, bg="white")
        form.pack(fill="both", expand=True, padx=35)

        for field in field_names:
            tk.Label(
                form, text=field,
                bg="white", fg="#344054",
                font=("Arial", 10, "bold")
            ).pack(anchor="w", pady=(8, 2))

            entry = tk.Entry(form, font=("Arial", 11), width=38)
            entry.pack(fill="x", ipady=5)
            entries[field] = entry

        if values:
            for entry, value in zip(entries.values(), values[1:]):
                entry.insert(0, str(value))

        def save_product():
            name = entries["Product Name"].get().strip()
            category = entries["Category"].get().strip()

            if not name or not category:
                messagebox.showerror(
                    "Missing Information",
                    "Product name and category are required.",
                    parent=window
                )
                return

            try:
                price = float(entries["Price"].get())
                stock = int(entries["Current Stock"].get())
                minimum = int(entries["Minimum Stock"].get())
                ideal = int(entries["Ideal Stock"].get())

                if price < 0 or stock < 0 or minimum < 0 or ideal < 0:
                    raise ValueError("Values cannot be negative.")

                if ideal < minimum:
                    raise ValueError(
                        "Ideal stock must be greater than or equal to minimum stock."
                    )

            except ValueError as error:
                messagebox.showerror(
                    "Invalid Input", str(error), parent=window
                )
                return

            if values:
                success = update_product_db(
                    database_id, name, category, price,
                    stock, minimum, ideal
                )
            else:
                success = add_product_db(
                    name, category, price, stock, minimum, ideal
                )

            if success:
                messagebox.showinfo(
                    "Success",
                    "Product saved successfully.",
                    parent=window
                )
                window.destroy()
                self.show_products()

        tk.Button(
            window,
            text="Save Product",
            command=save_product,
            bg="#198754",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=25,
            pady=10,
            relief="flat"
        ).pack(pady=20)

    def delete_product(self):
        if not self.product_table:
            return

        selected = self.product_table.selection()
        if not selected:
            messagebox.showwarning(
                "Select Product",
                "Please select a product to delete."
            )
            return

        values = self.product_table.item(selected[0], "values")
        product_id = selected[0]
        product_name =values[1]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete '{product_name}'?"
        )

        if confirm and delete_product_db(product_id):
            messagebox.showinfo(
                "Deleted", "Product deleted successfully."
            )
            self.show_products()

    def show_inventory(self):
        self.clear_content()
        self.create_heading(
            "Inventory Overview",
            "Current stock levels for all products."
        )

        products = get_all_products()
        self.create_product_table(products, self.content)

  
    def show_restocking(self):
        self.clear_content()
        self.create_heading(
            "Smart Restocking Recommendations",
            "Stock priority, suggested purchase quantity, and estimated purchase cost."
        )

        products = get_all_products()
        recommendations = []

        critical_count = 0
        high_count = 0
        medium_count = 0
        total_order_cost = 0.0

        for product in products:
            stock = int(product["stock"])
            minimum = int(product["minimum_stock"])
            ideal = int(product["ideal_stock"])
            price = float(product["price"])

            if stock == 0:
                status = "Out of Stock"
                priority = "Critical"
                critical_count += 1
            elif stock <= minimum * 0.5:
                status = "Very Low Stock"
                priority = "High"
                high_count += 1
            elif stock <= minimum:
                status = "Low Stock"
                priority = "Medium"
                medium_count += 1
            else:
                status = "Sufficient"
                priority = "Normal"

            if priority != "Normal":
                order_quantity = max(0, ideal - stock)
                estimated_cost = order_quantity * price
                total_order_cost += estimated_cost

                recommendations.append({
                    "id": product["id"],
                    "name": product["name"],
                    "stock": stock,
                    "minimum": minimum,
                    "ideal": ideal,
                    "status": status,
                    "priority": priority,
                    "order": order_quantity,
                    "cost": estimated_cost
                })

        priority_order = {"Critical": 1, "High": 2, "Medium": 3}
        recommendations.sort(
            key=lambda item: priority_order[item["priority"]]
        )

        summary_frame = tk.Frame(self.content, bg="#f4f6f9")
        summary_frame.pack(fill="x", padx=20, pady=10)

        self.create_summary_card(summary_frame, "Critical", critical_count)
        self.create_summary_card(summary_frame, "High Priority", high_count)
        self.create_summary_card(summary_frame, "Medium Priority", medium_count)
        self.create_summary_card(
            summary_frame, "Estimated Cost", f"₹{total_order_cost:,.2f}"
        )

        tk.Label(
            self.content,
            text="Recommended Purchase List",
            font=("Arial", 15, "bold"),
            bg="#f4f6f9",
            fg="#202c3b"
        ).pack(anchor="w", padx=30, pady=(18, 5))

        columns = (
            "id", "name", "stock", "minimum", "ideal",
            "status", "priority", "order", "cost"
        )

        table_frame = tk.Frame(self.content, bg="white")
        table_frame.pack(fill="both", expand=True, padx=25, pady=8)

        table = ttk.Treeview(
            table_frame, columns=columns, show="headings"
        )

        headings = {
            "id": "ID",
            "name": "Product",
            "stock": "Current Stock",
            "minimum": "Minimum",
            "ideal": "Ideal Stock",
            "status": "Stock Status",
            "priority": "Priority",
            "order": "Order Quantity",
            "cost": "Estimated Cost"
        }

        widths = {
            "id": 45,
            "name": 140,
            "stock": 90,
            "minimum": 80,
            "ideal": 80,
            "status": 115,
            "priority": 85,
            "order": 105,
            "cost": 120
        }

        for column in columns:
            table.heading(column, text=headings[column])
            table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar_y = ttk.Scrollbar(
            table_frame, orient="vertical", command=table.yview
        )
        scrollbar_x = ttk.Scrollbar(
            table_frame, orient="horizontal", command=table.xview
        )
        table.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        table.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        table.tag_configure("Critical", foreground="#c0392b")
        table.tag_configure("High", foreground="#e67e22")
        table.tag_configure("Medium", foreground="#b7950b")

        for item in recommendations:
            table.insert(
                "",
                "end",
                values=(
                    item["id"],
                    item["name"],
                    item["stock"],
                    item["minimum"],
                    item["ideal"],
                    item["status"],
                    item["priority"],
                    item["order"],
                    f'₹{item["cost"]:,.2f}'
                ),
                tags=(item["priority"],)
            )

        if not recommendations:
            tk.Label(
                self.content,
                text="All products have sufficient stock!",
                font=("Arial", 13, "bold"),
                bg="#f4f6f9",
                fg="#198754"
            ).pack(pady=12)

        total_frame = tk.Frame(
            self.content, bg="#202c3b", padx=20, pady=14
        )
        total_frame.pack(fill="x", padx=25, pady=(5, 15))

        tk.Label(
            total_frame,
            text="Total Estimated Purchase Cost",
            font=("Arial", 12, "bold"),
            bg="#202c3b",
            fg="white"
        ).pack(side="left")

        tk.Label(
            total_frame,
            text=f"₹{total_order_cost:,.2f}",
            font=("Arial", 15, "bold"),
            bg="#202c3b",
            fg="#58d68d"
        ).pack(side="right")


    def show_reports(self):
        self.clear_content()
        self.create_heading(
            "Inventory Reports",
            "Summary of inventory quantity, stock alerts, and estimated value."
        )

        products = get_all_products()

        total_products = len(products)
        total_stock = sum(int(p["stock"]) for p in products)
        low_stock = sum(
            1 for p in products
            if 0 < int(p["stock"]) <= int(p["minimum_stock"])
        )
        out_of_stock = sum(
            1 for p in products if int(p["stock"]) == 0
        )
        inventory_value = sum(
            float(p["price"]) * int(p["stock"]) for p in products
        )

        report_items = [
            ("Total Products", total_products),
            ("Total Stock Quantity", total_stock),
            ("Low Stock Products", low_stock),
            ("Out of Stock Products", out_of_stock),
            ("Estimated Inventory Value", f"₹{inventory_value:,.2f}")
        ]

        for label, value in report_items:
            row = tk.Frame(
                self.content,
                bg="white",
                padx=20,
                pady=17,
                highlightbackground="#e0e4e8",
                highlightthickness=1
            )
            row.pack(fill="x", padx=40, pady=7)

            tk.Label(
                row,
                text=label,
                font=("Arial", 11),
                bg="white",
                fg="#344054"
            ).pack(side="left")

            tk.Label(
                row,
                text=str(value),
                font=("Arial", 12, "bold"),
                bg="white",
                fg="#2878c8"
            ).pack(side="right")

if __name__ == "__main__":
    root = tk.Tk()
    app = SmartInventory(root)
    root.mainloop()
