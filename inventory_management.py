
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# DATABASE
conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL
)
""")
conn.commit()

# COLORS
BG = "#080D1A"
SIDEBAR = "#0D1526"
CARD = "#111D32"
CYAN = "#00D5FF"
WHITE = "#FFFFFF"
MUTED = "#91A2BC"
GREEN = "#20C997"
RED = "#FF647C"


class InventoryApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Inventory Management System")
        self.root.geometry("1200x720")
        self.root.minsize(1000, 650)
        self.root.configure(bg=BG)

        self.selected_id = None
        self.setup_style()
        self.create_layout()
        self.show_dashboard()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=CARD,
            foreground=WHITE,
            fieldbackground=CARD,
            rowheight=35,
            borderwidth=0,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Treeview.Heading",
            background="#1B2B45",
            foreground=CYAN,
            font=("Segoe UI", 10, "bold"),
            relief="flat"
        )
        style.map(
            "Treeview",
            background=[("selected", "#174B65")],
            foreground=[("selected", WHITE)]
        )

    def create_layout(self):
        self.sidebar = tk.Frame(
            self.root, bg=SIDEBAR, width=220
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="INVENTORY",
            bg=SIDEBAR, fg=CYAN,
            font=("Segoe UI", 19, "bold")
        ).pack(pady=(35, 5))

        tk.Label(
            self.sidebar,
            text="MANAGEMENT SYSTEM",
            bg=SIDEBAR, fg=MUTED,
            font=("Segoe UI", 8)
        ).pack(pady=(0, 40))

        self.nav_button("Dashboard", self.show_dashboard)
        self.nav_button("Inventory", self.show_inventory)
        self.nav_button("Reports", self.show_reports)

        tk.Label(
            self.sidebar,
            text="PYTHON + SQLITE",
            bg=SIDEBAR, fg=MUTED,
            font=("Segoe UI", 9)
        ).pack(side="bottom", pady=25)

        self.main = tk.Frame(self.root, bg=BG)
        self.main.pack(side="right", fill="both", expand=True)

    def nav_button(self, text, command):
        tk.Button(
            self.sidebar,
            text="   " + text,
            command=command,
            bg=SIDEBAR, fg=WHITE,
            activebackground="#1B2B45",
            activeforeground=CYAN,
            font=("Segoe UI", 11),
            anchor="w", relief="flat",
            bd=0, padx=20, pady=14,
            cursor="hand2"
        ).pack(fill="x", padx=10, pady=4)

    def clear_page(self):
        for widget in self.main.winfo_children():
            widget.destroy()

    # DASHBOARD
    def show_dashboard(self):
        self.clear_page()

        tk.Label(
            self.main,
            text="Dashboard Overview",
            bg=BG, fg=WHITE,
            font=("Segoe UI", 23, "bold")
        ).pack(anchor="w", padx=30, pady=(30, 5))

        tk.Label(
            self.main,
            text="Welcome to your inventory management system",
            bg=BG, fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", padx=30)

        cursor.execute("""
            SELECT COUNT(*), COALESCE(SUM(quantity), 0),
            COALESCE(SUM(quantity * price), 0)
            FROM items
        """)
        products, stock, value = cursor.fetchone()

        cards = tk.Frame(self.main, bg=BG)
        cards.pack(fill="x", padx=20, pady=30)

        self.create_card(cards, "TOTAL PRODUCTS", products, CYAN)
        self.create_card(cards, "TOTAL STOCK", stock, GREEN)
        self.create_card(
            cards, "INVENTORY VALUE",
            f"Rs. {value:,.2f}", "#B18CFF"
        )

        tk.Label(
            self.main,
            text="Recent Inventory Items",
            bg=BG, fg=WHITE,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", padx=30, pady=(10, 15))

        self.create_table(self.main)
        self.load_items()

    def create_card(self, parent, title, value, color):
        card = tk.Frame(parent, bg=CARD, height=125)
        card.pack(side="left", fill="both", expand=True, padx=10)
        card.pack_propagate(False)

        tk.Label(
            card, text=title,
            bg=CARD, fg=MUTED,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=18, pady=(20, 8))

        tk.Label(
            card, text=value,
            bg=CARD, fg=color,
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w", padx=18)

    # INVENTORY
    def show_inventory(self):
        self.clear_page()
        self.selected_id = None

        tk.Label(
            self.main,
            text="Inventory Management",
            bg=BG, fg=WHITE,
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w", padx=30, pady=(25, 15))

        form = tk.Frame(self.main, bg=CARD)
        form.pack(fill="x", padx=30, pady=10)

        self.name_var = tk.StringVar()
        self.qty_var = tk.StringVar()
        self.price_var = tk.StringVar()
        self.search_var = tk.StringVar()

        fields = [
            ("Product Name", self.name_var),
            ("Quantity", self.qty_var),
            ("Price", self.price_var)
        ]

        for i, (label, variable) in enumerate(fields):
            tk.Label(
                form, text=label,
                bg=CARD, fg=MUTED,
                font=("Segoe UI", 9)
            ).grid(row=0, column=i, padx=12, pady=(15, 5), sticky="w")

            tk.Entry(
                form, textvariable=variable,
                bg="#1A2940", fg=WHITE,
                insertbackground=WHITE,
                relief="flat", font=("Segoe UI", 11),
                width=23
            ).grid(row=1, column=i, padx=12, pady=(0, 15), ipady=9)

        buttons = tk.Frame(form, bg=CARD)
        buttons.grid(row=2, column=0, columnspan=3,
                     padx=12, pady=(0, 15), sticky="w")

        self.action_button(buttons, "Add Product", self.add_item, GREEN)
        self.action_button(buttons, "Update", self.update_item, CYAN)
        self.action_button(buttons, "Delete", self.delete_item, RED)
        self.action_button(buttons, "Clear", self.clear_fields, "#52647D")

        search_frame = tk.Frame(self.main, bg=BG)
        search_frame.pack(fill="x", padx=30, pady=12)

        tk.Label(
            search_frame, text="Search Product:",
            bg=BG, fg=WHITE,
            font=("Segoe UI", 10)
        ).pack(side="left", padx=(0, 10))

        search = tk.Entry(
            search_frame, textvariable=self.search_var,
            bg=CARD, fg=WHITE,
            insertbackground=WHITE,
            relief="flat", font=("Segoe UI", 11), width=30
        )
        search.pack(side="left", ipady=7)
        search.bind("<KeyRelease>", self.search_items)

        tk.Button(
            search_frame, text="Refresh",
            command=self.load_items,
            bg="#1B2B45", fg=CYAN,
            relief="flat", padx=15, pady=7,
            cursor="hand2"
        ).pack(side="left", padx=10)

        self.create_table(self.main)
        self.load_items()

    def action_button(self, parent, text, command, color):
        tk.Button(
            parent, text=text, command=command,
            bg=color, fg=BG,
            font=("Segoe UI", 9, "bold"),
            relief="flat", padx=15, pady=8,
            cursor="hand2"
        ).pack(side="left", padx=(0, 8))

    # TABLE
    def create_table(self, parent):
        container = tk.Frame(parent, bg=CARD)
        container.pack(fill="both", expand=True, padx=30, pady=10)

        columns = ("ID", "Name", "Quantity", "Price", "Total Value")
        self.table = ttk.Treeview(
            container, columns=columns,
            show="headings", height=10
        )

        widths = [60, 240, 120, 140, 170]

        for col, width in zip(columns, widths):
            self.table.heading(col, text=col)
            self.table.column(col, width=width, anchor="center")

        scrollbar = ttk.Scrollbar(
            container, orient="vertical",
            command=self.table.yview
        )
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.table.bind("<<TreeviewSelect>>", self.select_item)

    def load_items(self):
        if not hasattr(self, "table"):
            return

        for row in self.table.get_children():
            self.table.delete(row)

        cursor.execute("SELECT * FROM items ORDER BY id DESC")
        for item in cursor.fetchall():
            total = item[2] * item[3]
            self.table.insert(
                "", "end",
                values=(
                    item[0], item[1], item[2],
                    f"Rs. {item[3]:.2f}",
                    f"Rs. {total:.2f}"
                )
            )

    # ADD
    def add_item(self):
        name = self.name_var.get().strip()
        qty = self.qty_var.get().strip()
        price = self.price_var.get().strip()

        if not name or not qty or not price:
            messagebox.showwarning(
                "Missing Information", "Please fill all fields."
            )
            return

        try:
            quantity = int(qty)
            cost = float(price)
            if quantity < 0 or cost < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Quantity and price must be non-negative numbers."
            )
            return

        cursor.execute(
            "INSERT INTO items (name, quantity, price) VALUES (?, ?, ?)",
            (name, quantity, cost)
        )
        conn.commit()
        messagebox.showinfo("Success", "Product added successfully!")
        self.clear_fields()
        self.load_items()

    # SELECT
    def select_item(self, event):
        selected = self.table.selection()
        if not selected:
            return

        values = self.table.item(selected[0], "values")
        self.selected_id = values[0]

        if hasattr(self, "name_var"):
            self.name_var.set(values[1])
            self.qty_var.set(values[2])
            self.price_var.set(values[3].replace("Rs. ", ""))

    # UPDATE
    def update_item(self):
        if not self.selected_id:
            messagebox.showwarning(
                "Select Product", "Please select a product from the table."
            )
            return

        name = self.name_var.get().strip()
        qty = self.qty_var.get().strip()
        price = self.price_var.get().strip()

        if not name or not qty or not price:
            messagebox.showwarning(
                "Missing Information", "Please fill all fields."
            )
            return

        try:
            quantity = int(qty)
            cost = float(price)
            if quantity < 0 or cost < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Input", "Enter valid non-negative values."
            )
            return

        cursor.execute("""
            UPDATE items SET name=?, quantity=?, price=? WHERE id=?
        """, (name, quantity, cost, self.selected_id))
        conn.commit()

        messagebox.showinfo("Success", "Product updated successfully!")
        self.clear_fields()
        self.load_items()

    # DELETE
    def delete_item(self):
        if not self.selected_id:
            messagebox.showwarning(
                "Select Product", "Please select a product first."
            )
            return

        if messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this product?"
        ):
            cursor.execute(
                "DELETE FROM items WHERE id=?", (self.selected_id,)
            )
            conn.commit()
            messagebox.showinfo("Deleted", "Product deleted successfully!")
            self.clear_fields()
            self.load_items()

    # SEARCH
    def search_items(self, event=None):
        if not hasattr(self, "table"):
            return

        keyword = self.search_var.get().strip()

        for row in self.table.get_children():
            self.table.delete(row)

        cursor.execute(
            "SELECT * FROM items WHERE name LIKE ? ORDER BY id DESC",
            ("%" + keyword + "%",)
        )

        for item in cursor.fetchall():
            total = item[2] * item[3]
            self.table.insert(
                "", "end",
                values=(
                    item[0], item[1], item[2],
                    f"Rs. {item[3]:.2f}",
                    f"Rs. {total:.2f}"
                )
            )

    # CLEAR
    def clear_fields(self):
        if hasattr(self, "name_var"):
            self.name_var.set("")
            self.qty_var.set("")
            self.price_var.set("")

        self.selected_id = None

        if hasattr(self, "table"):
            for selected in self.table.selection():
                self.table.selection_remove(selected)

    # REPORTS
    def show_reports(self):
        self.clear_page()

        tk.Label(
            self.main, text="Inventory Reports",
            bg=BG, fg=WHITE,
            font=("Segoe UI", 23, "bold")
        ).pack(anchor="w", padx=30, pady=30)

        cursor.execute("""
            SELECT COUNT(*), COALESCE(SUM(quantity), 0),
            COALESCE(SUM(quantity * price), 0)
            FROM items
        """)
        products, stock, value = cursor.fetchone()

        report = tk.Frame(self.main, bg=CARD)
        report.pack(fill="x", padx=30, pady=10)

        details = [
            ("Total Products", products),
            ("Total Stock Quantity", stock),
            ("Total Inventory Value", f"Rs. {value:,.2f}")
        ]

        for label, number in details:
            tk.Label(
                report, text=label,
                bg=CARD, fg=MUTED,
                font=("Segoe UI", 12)
            ).pack(anchor="w", padx=25, pady=(20, 3))

            tk.Label(
                report, text=str(number),
                bg=CARD, fg=CYAN,
                font=("Segoe UI", 19, "bold")
            ).pack(anchor="w", padx=25, pady=(0, 12))

        tk.Label(
            self.main,
            text="Report values are calculated from saved inventory records.",
            bg=BG, fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", padx=30, pady=15)


# RUN APPLICATION
if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryApp(root)

    def close_app():
        conn.close()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", close_app)
    root.mainloop()
