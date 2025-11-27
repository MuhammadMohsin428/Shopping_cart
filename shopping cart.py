import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import json



# Database setup
def setup_database():
    conn = sqlite3.connect('shopping_cart.db')
    cursor = conn.cursor()

    # create order table
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS orders
                   (id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_data TEXT NOT NULL,
                    total_amount REAL NOT NULL,
                    customer_name TEXT,
                    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    status TEXT DEFAULT 'pending'
                   )
                ''')

    # Create Inventory Table

    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS inventory
                   (
                       item_name TEXT PRIMARY KEY,
                       price REAL NOT NULL,
                       stock INTEGER DEFAULT 100,
                       category TEXT,
                       description TEXT
                   )
                   ''')
    # Insert initial menu Items with multiple categories
    menu_items = [
        # Food Items
        ("🍔 Hamburger", 12.75, 50, "Food", "Delicious beef burger with cheese"),
        ("🍕 Slice of Pizza", 8.6, 30, "Food", "Cheesy pizza slice"),
        ("🍟 French Fries", 5.6, 100, "Food", "Crispy golden fries"),
        ("🍣 Sushi", 25.7, 20, "Food", "Fresh salmon sushi"),
        ("🥗 Green Salad", 5.9, 40, "Food", "Fresh vegetable salad"),
        ("🥘 Paella", 19.99, 15, "Food", "Spanish rice dish"),
        ("☕ Hot Beverage", 15.10, 60, "Food", "Hot coffee or tea"),
        ("🥤 Cold Beverage", 14.20, 60, "Food", "Refreshing cold drink"),
        ("🍦 Ice Cream", 10.23, 25, "Food", "Vanilla ice cream"),
        ("🎂 Cake", 8.6, 30, "Food", "Chocolate cake slice"),
        ("🥯 Bagel", 3.5, 25, "Food", "Freshly baked soft bagel"),
        ("🥨 Pretzel", 4.0, 20, "Food", "Warm salted pretzel snack"),
        ("🍿 Popcorn", 2.8, 40, "Food", "Buttery hot popcorn"),

        # Cosmetics
        ("💄 Lipstick", 25.99, 40, "Cosmetics", "Matte finish lipstick"),
        ("🧴 Moisturizer", 35.50, 30, "Cosmetics", "Hydrating face cream"),
        ("👁️ Mascara", 18.75, 25, "Cosmetics", "Volumizing mascara"),
        ("🧼 Face Wash", 12.99, 50, "Cosmetics", "Gentle cleansing foam"),
        ("💅 Nail Polish", 8.99, 60, "Cosmetics", "Long-lasting nail color"),
        ("🌞 Sunscreen", 22.45, 35, "Cosmetics", "SPF 50 protection"),
        ("💆 Face Mask", 15.25, 20, "Cosmetics", "Hydrating sheet mask"),
        ("👃 Perfume", 45.99, 15, "Cosmetics", "Floral fragrance"),
        ("🧴 Body Lotion", 6.5, 30, "Cosmetics", "Hydrating body lotion for smooth skin"),
        ("🪒 Razor", 3.0, 50, "Cosmetics", "Stainless steel shaving razor"),
        ("🧼 Soap Bar", 1.5, 60, "Cosmetics", "Refreshing scented soap bar"),
        ("🧖 Face Scrub", 4.8, 25, "Cosmetics", "Gentle exfoliating face scrub"),
        ("🪥 Toothbrush", 1.2, 80, "Cosmetics", "Soft-bristle toothbrush"),
        ("🦷 Toothpaste", 2.5, 55, "Cosmetics", "Mint-flavored whitening toothpaste"),
        ("🧽 Makeup Remover", 5.0, 20, "Cosmetics", "Gentle makeup removal solution"),
        ("🧴 Shampoo", 4.5, 40, "Cosmetics", "Nourishing hair shampoo"),
        ("🧴 Conditioner", 4.8, 35, "Cosmetics", "Moisturizing hair conditioner"),
        ("💅 Cuticle Oil", 3.2, 25, "Cosmetics", "Nail & cuticle nourishing oil"),
        ("🧼 Body Wash", 5.0, 30, "Cosmetics", "Fresh scented body cleansing wash"),
        ("🪮 Hair Comb", 1.0, 70, "Cosmetics", "Anti-static hair comb"),
        ("💄 Lip Balm", 2.0, 40, "Cosmetics", "Moisturizing lip balm"),
        ("🧴 Hand Cream", 3.5, 30, "Cosmetics", "Softening hand moisturizer"),
        ("🧴 Hair Serum", 6.0, 20, "Cosmetics", "Anti-frizz hair shine serum"),

        # Grocery
        ("🍞 Bread", 3.99, 80, "Grocery", "Fresh whole wheat bread"),
        ("🥛 Milk", 2.49, 60, "Grocery", "Fresh dairy milk"),
        ("🥚 Eggs", 4.99, 100, "Grocery", "Farm fresh eggs"),
        ("🍎 Apples", 5.99, 70, "Grocery", "Red delicious apples"),
        ("🍌 Bananas", 1.99, 90, "Grocery", "Fresh bananas"),
        ("🍚 Rice", 8.99, 40, "Grocery", "Basmati rice 2kg"),
        ("🍝 Pasta", 3.49, 55, "Grocery", "Italian pasta"),
        ("🫒 Olive Oil", 12.99, 25, "Grocery", "Extra virgin olive oil"),
        ("🍅 Tomatoes", 4.5, 50, "Grocery", "Fresh red tomatoes"),
        ("🥕 Carrots", 3.0, 60, "Grocery", "Organic carrots"),
        ("🥔 Potatoes", 2.5, 70, "Grocery", "Fresh farm potatoes"),
        ("🧅 Onions", 2.0, 80, "Grocery", "Yellow onions, good for cooking"),
        ("🧄 Garlic", 1.5, 40, "Grocery", "Fresh garlic cloves"),
        ("🥬 Lettuce", 3.5, 35, "Grocery", "Crispy green lettuce"),
        ("🥦 Broccoli", 5.0, 25, "Grocery", "Fresh broccoli heads"),
        ("🌽 Corn", 2.2, 50, "Grocery", "Sweet corn cobs"),
        ("🥫 Tomato Sauce", 3.8, 40, "Grocery", "Canned tomato sauce"),
        ("🥫 Beans", 2.5, 60, "Grocery", "Canned beans for cooking"),
        ("🥩 Chicken", 12.5, 30, "Grocery", "Fresh chicken pieces"),
        ("🥓 Bacon", 8.5, 25, "Grocery", "Smoked bacon slices"),
        ("🧈 Butter", 4.5, 40, "Grocery", "Creamy unsalted butter"),
        ("🧂 Salt", 1.2, 100, "Grocery", "Table salt for everyday use"),
        ("🌶️ Chilli Powder", 2.0, 50, "Grocery", "Spicy chili powder"),
        ("🥫 Canned Tuna", 5.5, 35, "Grocery", "Premium canned tuna"),
        ("🫘 Lentils", 3.5, 45, "Grocery", "Red lentils for cooking"),
        ("🫘 Chickpeas", 3.8, 40, "Grocery", "Dried chickpeas for meals"),
        ("🥛 Yogurt", 2.8, 60, "Grocery", "Fresh plain yogurt"),
        ("🧃 Juice", 3.5, 50, "Grocery", "Fruit juice 1L bottle"),

        # Electronics
        ("📱 Phone Case", 15.99, 45, "Electronics", "Protective phone case"),
        ("🔌 Charger", 19.99, 35, "Electronics", "Fast charging cable"),
        ("🎧 Headphones", 89.99, 20, "Electronics", "Wireless headphones"),
        ("💾 USB Drive", 12.99, 60, "Electronics", "64GB USB 3.0"),
        ("🔋 Power Bank", 45.99, 25, "Electronics", "10000mAh power bank"),
        ("⌨️ Keyboard", 35.50, 30, "Electronics", "Mechanical keyboard"),
        ("🖱️ Mouse", 25.75, 40, "Electronics", "Wireless optical mouse"),
        ("📷 Digital Camera", 299.99, 15, "Electronics", "Compact digital camera with 20MP sensor"),
        ("⌚ Smart Watch", 149.99, 25, "Electronics", "Fitness tracking smartwatch"),
        ("📺 LED TV", 499.99, 10, "Electronics", "42-inch Full HD LED TV"),
        ("🎮 Gaming Console", 399.99, 12, "Electronics", "Latest generation gaming console"),
        ("🖥️ Desktop Monitor", 199.99, 20, "Electronics", "24-inch Full HD monitor"),
        ("🎥 Action Camera", 249.99, 18, "Electronics", "Waterproof 4K action camera"),
        ("🎧 Bluetooth Earbuds", 79.99, 30, "Electronics", "Wireless in-ear earbuds"),
        ("🖨️ Printer", 129.99, 10, "Electronics", "All-in-one inkjet printer"),
        ("📡 WiFi Router", 89.99, 25, "Electronics", "High-speed dual band router"),
        ("💻 Laptop", 799.99, 8, "Electronics", "14-inch laptop with 16GB RAM"),
        ("🔊 Bluetooth Speaker", 59.99, 40, "Electronics", "Portable wireless speaker"),
        ("🎤 Microphone", 49.99, 35, "Electronics", "USB condenser microphone"),
        ("📀 External Hard Drive", 99.99, 20, "Electronics", "1TB external storage"),
        ("📱 Tablet", 299.99, 15, "Electronics", "10-inch touchscreen tablet"),
        ("🕹️ Joystick", 39.99, 25, "Electronics", "Ergonomic gaming joystick"),

        # Clothing
        ("👕 T-Shirt", 19.99, 50, "Clothing", "Cotton t-shirt"),
        ("👖 Jeans", 49.99, 35, "Clothing", "Blue denim jeans"),
        ("👗 Dress", 65.99, 20, "Clothing", "Summer floral dress"),
        ("🧥 Jacket", 89.99, 15, "Clothing", "Winter jacket"),
        ("👟 Sneakers", 79.99, 25, "Clothing", "Sports sneakers"),
        ("🧦 Socks", 8.99, 80, "Clothing", "Cotton socks pack"),
        ("🎒 Backpack", 45.50, 30, "Clothing", "School backpack"),
        ("🧢 Cap", 14.99, 40, "Clothing", "Adjustable baseball cap"),
        ("🧣 Scarf", 19.99, 30, "Clothing", "Woolen winter scarf"),
        ("🧤 Gloves", 12.99, 50, "Clothing", "Warm winter gloves"),
        ("👒 Sun Hat", 24.99, 20, "Clothing", "Wide-brimmed summer hat"),
        ("👔 Tie", 15.50, 35, "Clothing", "Silk neck tie"),
        ("🩳 Shorts", 29.99, 25, "Clothing", "Casual summer shorts"),
        ("🩱 Swimsuit", 39.99, 20, "Clothing", "One-piece swimsuit"),
        ("👘 Kimono", 59.99, 10, "Clothing", "Traditional Japanese kimono"),
        ("🥿 Loafers", 49.99, 30, "Clothing", "Comfortable slip-on loafers"),
        ("👞 Formal Shoes", 69.99, 25, "Clothing", "Men's leather formal shoes"),
        ("🩲 Boxer Shorts", 12.99, 60, "Clothing", "Men's cotton boxers"),
        ("👚 Blouse", 34.99, 30, "Clothing", "Elegant women's blouse"),
        ("🧵 Belt", 19.99, 40, "Clothing", "Leather belt with buckle"),
        ("👢 Boots", 89.99, 15, "Clothing", "High-quality leather boots"),
        ("🧺 Raincoat", 59.99, 20, "Clothing", "Waterproof raincoat")

    ]

    cursor.executemany('''
    INSERT OR REPLACE INTO inventory (item_name, price, stock, category, description)
    VALUES (?, ?, ?, ?, ?)
    ''', menu_items)

    conn.commit()
    conn.close()
setup_database()
class ShoppingCartApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🛒 Universal Shopping Cart System")
        self.root.geometry('1400x900')
        self.root.configure(bg='#f0f0f0')

        self.cart = {}
        self.total_cost = 0
        self.quantity_labels = {}
        self.order_history = []

        # Load MENU From Database
        self.menu = self.load_menu_from_db()

        self.setup_ui()
        self.load_order_history()

    def load_menu_from_db(self):
        conn = sqlite3.connect('shopping_cart.db')
        cursor = conn.cursor()
        cursor.execute("SELECT item_name, price, stock, category, description FROM inventory")
        menu_items = cursor.fetchall()
        conn.close()

        return {item[0]: {"price": item[1], "stock": item[2], "category": item[3], "description": item[4]} for item in menu_items}

    def setup_ui(self):
        # Create NOTEBOOK for Tabs
        self.notebook=ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Shopping Tab
        self.shopping_frame = tk.Frame(self.notebook, bg='#f0f0f0')
        self.notebook.add(self.shopping_frame, text='🛍️ Shop Now')
        # Admin Tab
        self.admin_frame = tk.Frame(self.notebook, bg='#f0f0f0')
        self.notebook.add(self.admin_frame, text='⚙️ Admin Panel')
        # History Tab
        self.history_frame=tk.Frame(self.notebook, bg='#f0f0f0')
        self.notebook.add(self.history_frame, text='📊 Order History')

        self.setup_shopping_tab()
        self.setup_admin_tab()
        self.setup_history_tab()

    def setup_shopping_tab(self):
        # Header
        header_frame = tk.Frame(self.shopping_frame, bg='#4a90e2', height=80)
        header_frame.pack(fill='x', padx=10, pady=10)
        header_frame.pack_propagate(False)

        title_label = tk.Label(header_frame,text="🛒 Welcome to Universal Shopping Cart",
                              font=('Arial', 20, 'bold'), bg='#4a90e2', fg='white')
        title_label.pack(expand=True)

        # Main Content
        main_frame = tk.Frame(self.shopping_frame, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        # Left Frame - Products Category
        self.setup_products_with_categories(main_frame)

        # Right Frame - Cart
        self.setup_cart_section(main_frame)

    def setup_products_with_categories(self,parent):
        left_frame = tk.Frame(parent, bg='white', relief='raised', bd=2)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))

        # Search and Filter Section
        search_frame = tk.Frame(left_frame, bg='white')
        search_frame.pack(fill='x', padx=10, pady=10)

        tk.Label(search_frame, text="🔍 Search:", font=('Arial',10,'bold'), bg='white').pack(side='left')
        self.search_var=tk.StringVar()
        search_entry=tk.Entry(search_frame, textvariable=self.search_var, width=20)
        search_entry.pack(side='left', padx=5)
        search_entry.bind('<KeyRelease>', self.search_products)

        # Category filter
        category_frame = tk.Frame(left_frame, bg='white')
        category_frame.pack(fill='x', padx=10, pady=5)

        tk.Label(category_frame, text="Filter by Category:",
                 font=('Arial', 10, 'bold'), bg='white').pack(side='left')

        self.category_var = tk.StringVar(value="All")
        categories = ["All"] + list(set([item_data.get('category', 'Other') for item_data in self.menu.values()]))

        category_combo = ttk.Combobox(category_frame, textvariable=self.category_var, values=categories, state="readonly", width=15)
        category_combo.pack(side='left', padx=10)
        category_combo.bind('<<ComboboxSelected>>', self.filter_products)

        # Products Container
        self.products_container = tk.Frame(left_frame, bg='white')
        self.products_container.pack(fill='both', expand=True, padx=10, pady=10)
        self.create_product_items()
    def search_products(self, event=None):
        for widget in self.products_container.winfo_children():
            widget.destroy()
        self.create_product_items()

    def filter_products(self, event=None):
        for widget in self.products_container.winfo_children():
            widget.destroy()
        self.create_product_items()

    def create_product_items(self):
        canvas = tk.Canvas(self.products_container, bg='white', highlightthickness=0)
        scrollbar = tk.Scrollbar(self.products_container, orient='vertical', command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0,0), window=scrollable_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)

        row = 0
        selected_category = self.category_var.get()
        search_term = self.search_var.get().lower()

        for item, item_data in self.menu.items():
            # Apply Filter
            if selected_category != "All" and item_data.get('category') != selected_category:
                continue
            if search_term and search_term not in item.lower() and search_term not in item_data.get('description','').lower():
                continue

            price = item_data['price']
            stock = item_data['stock']
            description = item_data.get('description','')
            category = item_data.get('category','Other')

            item_frame= tk.Frame(scrollable_frame, bg='white', relief="raised", bd=1)
            item_frame.grid(row=row, column=0, sticky='ew', padx=5, pady=5)
            item_frame.columnconfigure(1, weight=1)

            # Item name, category and description
            stock_color = '#2ecc71' if stock > 10 else '#e74c3c' if stock > 0 else "#95a5a6"
            category_color = self.get_category_color(category)

            # Header with item name and category
            header_frame = tk.Frame(item_frame, bg='white')
            header_frame.grid(row=0, column=0, columnspan=2, sticky='ew', padx=10, pady=10)

            item_label = tk.Label(header_frame, text=item, font=('Arial',12,'bold'), bg='white', anchor='w')
            item_label.pack(side='left')

            category_label = tk.Label(header_frame, text=f"({category})", font=('Arial',9),bg='white', fg=category_color)
            category_label.pack(side='left',padx=5)

            price_label = tk.Label(header_frame, text=f"${price:.2f}", font=('Arial',12,'bold'), bg='white', fg='#e74c3c')
            price_label.pack(side='right')


            # Description
            if description:
                desc_label = tk.Label(item_frame,text=description, font=('Arial',9), bg='white', fg='#666666', wraplength=400, justify='left')
                desc_label.grid(row=1, column=0, columnspan=2, sticky='w', padx=10,pady=5)

            # Stock and Quantity Controls
            control_frame= tk.Frame(item_frame, bg='white')
            control_frame.grid(row=2, column=0, columnspan=2, sticky='ew', padx=10, pady=5)

            stock_label = tk.Label(control_frame, text=f"Stock:{stock}", font=('Arial',9), bg='white', fg=stock_color)
            stock_label.pack(side='left')

            # Quantity Control (only if in stock)
            if stock > 0 :
                qty_frame=tk.Frame(control_frame, bg='white')
                qty_frame.pack(side='right')

                minus_btn = tk.Button(qty_frame, text='-', width=3, command=lambda i=item: self.update_quantity(i, -1),
                                      bg='#e74c3c', fg='white', font=('Arial',10,'bold'))
                minus_btn.pack(side='left')

                qty_label = tk.Label(qty_frame, text='0', width=5, font=('Arial',10,'bold'), bg='white', relief='sunken', bd=1)
                qty_label.pack(side='left', padx=5)

                plus_btn = tk.Button(qty_frame, text='+', width=3, command=lambda i=item:self.update_quantity(i, 1),
                                     bg='#2ecc71', fg='white', font=('Arial',10,'bold'))
                plus_btn.pack(side='left')

                self.quantity_labels[item] = qty_label
            else:
                out_of_stock_label = tk.Label(control_frame, text='Out of Stock', font=('Arial',10,'bold'),
                                              bg='white', fg='#e74c3c')
                out_of_stock_label.pack(side='right')

            row += 1
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    def get_category_color(self, category):
        colors ={
            'Food': '#e74c3c',
            'Cosmetics': '#9b59b6',
            'Grocery': '#3498db',
            'Electronics': '#f39c12',
            'Clothing': '#2ecc71',
            'Other': '#95a5a6'
        }
        return colors.get(category, '#95a5a6')
    def setup_cart_section(self,parent):
        right_frame = tk.Frame(parent, bg='white', relief='raised', bd=2, width=400)
        right_frame.pack(side='right', fill='y', padx=(10,0))
        right_frame.pack_propagate(False)

        cart_label = tk.Label(right_frame, text='🛒 Your Shopping Cart',
                              font=('Arial', 16, 'bold'),bg='#45b7d1', fg='white',pady=10)
        cart_label.pack(fill='x')

        cart_content = tk.Frame(right_frame, bg='white')
        cart_content.pack(fill='both', expand=True, padx=10, pady=10)

        # Customer Info
        info_frame = tk.Frame(cart_content, bg='white')
        info_frame.pack(fill='x', pady=(0,10))

        tk.Label(info_frame, text='Customer Name:', bg='white', font=('Arial', 10, 'bold')).pack(side='left')
        self.customer_name = tk.Entry(info_frame, width=20, font=('Arial',10))
        self.customer_name.pack(side='left', padx=5)

        # Cart Listbox with better Formatting
        cart_listbox_frame = tk.Frame(cart_content, bg='white')
        cart_listbox_frame.pack(fill='both', expand=True)

        self.cart_listbox = tk.Listbox(cart_listbox_frame, font=('Arial',10), height=15)
        self.cart_listbox.pack(side='left', fill='both', expand=True)

        cart_scrollbar = tk.Scrollbar(cart_listbox_frame,orient='vertical')
        cart_scrollbar.pack(side='right', fill='y')

        self.cart_listbox.config(yscrollcommand=cart_scrollbar.set)
        cart_scrollbar.config(command=self.cart_listbox.yview)

        # Total Summary
        summary_frame = tk.Frame(cart_content, bg='white')
        summary_frame.pack(fill='x', pady=10)

        self.total_label = tk.Label(summary_frame, text='Total: $0.00', font=('Arial', 14, 'bold'), bg='white', fg='#2ecc71')
        self.total_label.pack()

        self.item_count_label = tk.Label(summary_frame, text='Items: 0', font=('Arial', 10), bg='white', fg='#666666')
        self.item_count_label.pack()

        # Buttons
        button_frame = tk.Frame(cart_content, bg='white')
        button_frame.pack(fill='x', pady=10)
        # Remove button
        tk.Button(button_frame, text='Remove Selected Item', command=self.remove_item, bg='#e74c3c', fg='white',
                  font=('Arial', 10, 'bold')).pack(fill='x', pady=5)
        # Clear button
        tk.Button(button_frame, text='Clear Cart', command=self.clear_cart, bg='#f39c12', fg='white',
                  font=('Arial', 10, 'bold')).pack(fill='x', pady=5)
        # Discount Button
        tk.Button(button_frame, text='Apply 10% Discount', command=self.apply_discount, bg='#9b59b6', fg='white',
                  font=('Arial', 10, 'bold')).pack(fill='x', pady=5)
        # Checkout Button
        tk.Button(button_frame, text='🛒 Checkout', command=self.checkout, bg='#2ecc71', fg='white',
                  font=('Arial', 12, 'bold')).pack(fill='x', pady=10)
        # ... (rest of the methods remain similar but updated for shopping cart context)
    def update_quantity(self, item, change):
        current_qty = self.cart.get(item, 0)
        new_qty = max(0, current_qty + change)

        # Check Stock Availablity
        available_stock = self.menu[item]['stock']
        if new_qty > available_stock:
            messagebox.showwarning("Stock Limit",f"Only {available_stock} {item} available in stock!")
            return
        if new_qty == 0:
            if item in self.cart:
                del self.cart[item]
        else:
            self.cart[item] = new_qty

        self.quantity_labels[item].config(text=str(new_qty))
        self.update_cart_display()

    def update_cart_display(self):
        self.cart_listbox.delete(0, tk.END)
        self.total_cost = 0
        total_items = 0

        for item, qty in self.cart.items():
            cost = self.menu[item]['price'] * qty
            self.total_cost += cost
            total_items += qty
            category = self.menu[item].get('category','Other')
            self.cart_listbox.insert(tk.END, f"{qty}x {item} (${self.menu[item]['price']:.2f} each)- ${cost:.2f}")

        self.total_label.config(text=f"Total: ${self.total_cost:.2f}")
        self.item_count_label.config(text=f"Items: {total_items}")

    def remove_item(self):
        try:
            selection = self.cart_listbox.curselection()
            if selection:
                item_text = self.cart_listbox.get(selection[0])
                item_name = item_text.split("x ")[1].split(" ($")[0]

                self.quantity_labels[item_name].config(text="0")
                del self.cart[item_name]
                self.update_cart_display()
        except:
            messagebox.showerror("Error", "Please Select an item to remove")

    def clear_cart(self):
        if messagebox.askyesno("Clear Cart", "are you sure you want to clear your cart?"):
            self.cart.clear()
            for label in self.quantity_labels.values():
                label.config(text="0")
            self.update_cart_display()

    def apply_discount(self):
        if self.total_cost > 0 :
            discount = self.total_cost * 0.10
            self.total_cost -= discount
            self.total_label.config(text=f"Total: ${self.total_cost:.2f} (10% discount applied!)")
            messagebox.showinfo("Discount",f"10% discount applied! You saved ${discount:.2f}")

    def checkout(self):
        if not self.cart:
            messagebox.showwarning("Empty Cart", "Your Cart is empty! Please Add some Items.")
            return

        customer_name = self.customer_name.get().strip()
        if not customer_name:
            messagebox.showwarning("Customer Info", "Please Enter your name!")
            return

        # Save order to database
        conn = sqlite3.connect('shopping_cart.db')
        cursor = conn.cursor()

        order_data = json.dumps(self.cart)
        cursor.execute('''INSERT INTO orders (order_data, total_amount, customer_name, status) VALUES (?,?,?,?)''',
                       (order_data, self.total_cost, customer_name,'completed'))

        # Update Inventory
        for item, qty in self.cart.items():
            cursor.execute('''UPDATE inventory SET stock = stock - ? WHERE item_name = ?''', (qty, item))

        conn.commit()
        order_id = cursor.lastrowid
        conn.close()

        # Generate Receipt
        receipt = self.generate_receipt(order_id, customer_name)
        messagebox.showinfo("Order Complete!  🎉",
                            f"Thank You {customer_name} for your order!\n\n {receipt}\n\n Order ID: #{order_id}")

        # Clear Cart And Refresh
        self.clear_cart()
        self.customer_name.delete(0, tk.END)
        self.load_order_history()
        self.refresh_inventory()
        self.filter_products()

    def generate_receipt(self, order_id, customer_name):
        receipt = f"========= 🧾 SHOPPING RECEIPT =========\n"
        receipt += f"Order ID: #{order_id}\n"
        receipt += f"Customer: {customer_name}\n"
        receipt += f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        receipt += f"{'Item':<25} {'Qty':<6} {'Price':<10} {'Total':<10}\n"
        receipt += "-" * 55 + "\n"

        for item, qty in self.cart.items():
            price = self.menu[item]['price']
            total = price * qty
            receipt += f"{item:<25} {qty:<6} ${price:<9.2f} ${total:<9.2f}\n"

        receipt += "-" * 55 + "\n"
        receipt += f"{'GRAND TOTAL':<25} {'':<6} {'':<10} ${self.total_cost:.2f}\n"
        receipt += "=" * 55
        return receipt

    def setup_admin_tab(self):
        # Admin panel setup (similar to previous but with more categories)
        tk.Label(self.admin_frame, text="📊 Store Management",
                 font=('Arial', 18, 'bold'),bg='#f0f0f0').pack(pady=10)

        # Inventory Management
        inv_frame = tk.Frame(self.admin_frame, bg='white', relief='raised', bd=2)
        inv_frame.pack(fill='both', expand=True, padx=20, pady=10)

        tk.Label(inv_frame, text="Inventory Management", font=('Arial', 14, 'bold'), bg='white').pack(pady=10)

        # TreeView For Inventory
        columns = ('Item', 'Price', 'Stock', 'Category', 'Description')
        self.inventory_tree = ttk.Treeview(inv_frame, columns=columns, show='headings', height=12)

        for col in columns:
            self.inventory_tree.heading(col, text=col)
            self.inventory_tree.column(col, width=120)

        self.inventory_tree.pack(fill='both', expand=True, padx=10, pady=10)
        self.refresh_inventory()

        # Inventory Control
        control_frame = tk.Frame(inv_frame, bg='white')
        control_frame.pack(fill='x', pady=10)

        tk.Button(control_frame, text="Refresh Inventory", command=self.refresh_inventory,
                  bg='#3498db', fg='white').pack(side='left', padx=5)
        tk.Button(control_frame, text="Update Stock", command=self.update_stock_dialog, bg='#2ecc71', fg='white').pack(side='left', padx=5)
        tk.Button(control_frame, text="Sales Report", command=self.show_sales_report, bg='#e67e22', fg='white').pack(side='left', padx=5)

    def setup_history_tab(self):
        tk.Label(self.history_frame, text='📈 Order History', font=('Arial', 18, 'bold'),
                 bg='#f0f0f0').pack(pady=10)

        # Order History Tree View
        columns = ('ID', 'Date', 'Customer', 'Amount', 'Status')
        self.history_tree = ttk.Treeview(self.history_frame, columns=columns, show='headings', height=15)

        for col in columns:
            self.history_tree.heading(col, text=col)
        self.history_tree.column('ID' , width=50)
        self.history_tree.column('Date', width=150)
        self.history_tree.column('Customer', width=150)
        self.history_tree.column('Amount', width=100)
        self.history_tree.column('Status', width=100)

        self.history_tree.pack(fill='both', expand=True, padx=20, pady=10)

        # Refresh Button
        tk.Button(self.history_frame, text='Refresh History', command=self.load_order_history,
                  bg='#3498db', fg='white', font=('Arial', 12)).pack(pady=10)

    def refresh_inventory(self):
        # Refresh Inventory TreeView
        for item in self.inventory_tree.get_children():
            self.inventory_tree.delete(item)

        conn = sqlite3.connect('shopping_cart.db')
        cursor = conn.cursor()
        cursor.execute("SELECT item_name, price, stock, category, description FROM inventory")

        for row in cursor.fetchall():
            self.inventory_tree.insert('', 'end', values=row)

        conn.close()
        # Update Menu Data
        self.menu = self.load_menu_from_db()
    def update_stock_dialog(self):
        selected = self.inventory_tree.selection()
        if not selected:
            messagebox.showwarning("Selection", "Please select an item to update!")
            return

        item_data = self.inventory_tree.item(selected[0])['values']

        # Create Update Dialog
        dialog = tk.Toplevel(self.root)
        dialog.title('Update Stock')
        dialog.geometry('400x250')

        tk.Label(dialog, text=f"Update {item_data[0]}", font=('Arial', 14, 'bold')).pack(pady=10)

        tk.Label(dialog, text="New Stock:").pack()
        stock_var = tk.StringVar(value=str(item_data[2]))
        stock_entry = tk.Entry(dialog, textvariable=stock_var, width=20)
        stock_entry.pack(pady=5)
        def update_stock():
            try:
                new_stock = int(stock_var.get())
                conn = sqlite3.connect('shopping_cart.db')
                cursor = conn.cursor()
                cursor.execute("UPDATE inventory SET stock = ? WHERE item_name = ?", (new_stock, item_data[0]))
                conn.commit()
                conn.close()

                self.refresh_inventory()
                self.filter_products()
                dialog.destroy()
                messagebox.showinfo("Success", "Stock Update Successfully!")
            except ValueError:
                messagebox.showerror("Error", "Please Enter a Valid Number!")
        tk.Button(dialog, text='Update', command=update_stock, bg='#2ecc71', fg='white', font=('Arial', 12)).pack(pady=10)
    def load_order_history(self):
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)

        conn = sqlite3.connect('shopping_cart.db')
        cursor = conn.cursor()
        cursor.execute('''SELECT id, order_date, customer_name, total_amount, status 
                          FROM orders ORDER BY order_date DESC LIMIT 50''')
        for row in cursor.fetchall():
            order_id, date, customer, amount, status = row
            self.history_tree.insert('', 'end', values=(order_id, date, customer, f"${amount:.2f}", status))

        conn.close()
    def show_sales_report(self):
        conn = sqlite3.connect('shopping_cart.db')
        cursor = conn.cursor()

        # Get Total Sales
        cursor.execute("SELECT SUM(total_amount) FROM orders WHERE status='completed'")
        total_sales = cursor.fetchone()[0] or 0

        # Get Today's Sales
        cursor.execute("SELECT SUM(total_amount) FROM orders WHERE date(order_date) = date('now')")
        today_sales = cursor.fetchone()[0] or 0

        # Get Total orders
        cursor.execute("SELECT COUNT (*) FROM orders WHERE status ='completed'")
        total_orders = cursor.fetchone()[0]

        # Get Sales By Category
        cursor.execute('''
                       SELECT i.category, SUM(i.price * j.value)
                       FROM orders o
                                JOIN json_each(o.order_data) AS j
                                JOIN inventory i ON i.item_name = j.key
                       WHERE o.status = 'completed'
                       GROUP BY i.category
                       ''')

        category_sales = cursor.fetchall()

        conn.close()

        report = f"📊 STORE SALES REPORT\n"
        report += f"{'=' * 40}\n"
        report += f"Total Sales: ${total_sales:.2f}\n"
        report += f"Today's Sales: ${today_sales:.2f}\n"
        report += f"Total Orders: {total_orders}\n"
        report += f"\n Sales by Category:\n"

        for category, sales in category_sales:
            report += f" {category}: ${sales:.2f}\n"
        report += f"{'=' * 40}"

        messagebox.showinfo("Sales Report", report)
# Run the Application
if __name__=="__main__":
    root = tk.Tk()
    app = ShoppingCartApp(root)
    root.mainloop()