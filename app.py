import sqlite3
import pandas as pd
import streamlit as st
import os

# --- ROBUST DATABASE INITIALIZATION ---
def init_db():
    db_file = "kay_ice_water.db"
    
    # If the database already exists and works, we don't need to rebuild it
    if os.path.exists(db_file):
        try:
            # Integrity check
            conn = sqlite3.connect(db_file)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM orders")
            conn.close()
            return # Healthy database, exit initialization!
        except Exception:
            # If broken, clean rebuild
            conn.close()
            try:
                os.remove(db_file)
            except Exception:
                pass

    # Build database cleanly from schema
    try:
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()
        with open("schema.sql", "r") as f:
            sql_script = f.read()
        cursor.executescript(sql_script)
        conn.commit()
    except Exception as e:
        st.error(f"Database setup error: {e}")
    finally:
        conn.close()

# Run setup
init_db()

# Page configuration
st.set_page_config(
    page_title="Kay Ice Water Co. | Portal", 
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- MIND-BLOWING CUSTOM CSS INJECTION ---
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');
        * { font-family: 'Inter', sans-serif; }
        .stApp {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: #f8fafc;
        }
        section[data-testid="stSidebar"] {
            background-color: #0b0f19 !important;
            border-right: 1px solid #1e293b;
        }
        .header-banner {
            background: linear-gradient(90deg, #0284c7 0%, #0369a1 50%, #075985 100%);
            padding: 30px;
            border-radius: 16px;
            text-align: center;
            box-shadow: 0 10px 25px rgba(2, 132, 199, 0.2);
            margin-bottom: 30px;
        }
        .header-banner h1 {
            color: #ffffff !important;
            font-weight: 800 !important;
            letter-spacing: -1px;
            margin: 0;
            font-size: 2.5rem;
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
        }
        .header-banner p {
            color: #bae6fd !important;
            font-size: 1.1rem;
            margin-top: 5px;
            font-weight: 300;
        }
        .stat-card {
            background: rgba(30, 41, 59, 0.7);
            border: 1px solid rgba(255, 255, 255, 0.05);
            padding: 24px;
            border-radius: 16px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.15);
            transition: transform 0.3s ease, border-color 0.3s ease;
            text-align: center;
        }
        .stat-card:hover {
            transform: translateY(-5px);
            border-color: #0284c7;
        }
        .stat-card h3 {
            color: #94a3b8 !important;
            font-size: 0.95rem !important;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 10px;
        }
        .stat-card h2 {
            color: #38bdf8 !important;
            font-size: 2.2rem !important;
            font-weight: 700 !important;
            margin: 0;
        }
        div[data-testid="stDataFrame"] {
            background: #0f172a;
            border-radius: 12px;
            border: 1px solid #1e293b;
            padding: 10px;
        }
        div.stButton > button {
            background: linear-gradient(90deg, #38bdf8 0%, #0284c7 100%) !important;
            color: white !important;
            font-weight: 600 !important;
            border: none !important;
            padding: 12px 24px !important;
            border-radius: 8px !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(2, 132, 199, 0.3) !important;
        }
        div.stButton > button:hover {
            transform: scale(1.02) !important;
            box-shadow: 0 6px 20px rgba(2, 132, 199, 0.5) !important;
        }
        div[data-testid="stExpander"] {
            background: rgba(30, 41, 59, 0.4) !important;
            border: 1px solid #1e293b !important;
            border-radius: 12px !important;
        }
    </style>
""", unsafe_allow_html=True)

# --- APP HEADER BANNER ---
st.markdown("""
    <div class="header-banner">
        <h1>💧 KAY ICE WATER COMPANY</h1>
        <p>Enterprise Operations, Logistics & Financial Ledger</p>
    </div>
""", unsafe_allow_html=True)

# Navigation sidebar
st.sidebar.markdown("<h2 style='color:#38bdf8; text-align:center;'>Navigation</h2>", unsafe_allow_html=True)
menu = ["📊 Reports Dashboard", "👥 Manage Customers", "📦 Products Catalog", "🚚 Manage Orders & Deliveries", "💳 Payments Gate"]
choice = st.sidebar.selectbox("", menu)

# --- DATABASE HELPER FUNCTIONS ---
def run_query(query, params=()):
    with sqlite3.connect("kay_ice_water.db") as conn:
        return pd.read_sql_query(query, conn, params=params)

def execute_db(query, params=()):
    with sqlite3.connect("kay_ice_water.db") as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()

# --- MODULE 1: REPORTS DASHBOARD ---
if choice == "📊 Reports Dashboard":
    st.subheader("🚀 Operations Analytics")
    
    total_sales = run_query("SELECT SUM(TotalAmount) as total FROM orders").iloc[0]['total'] or 0
    collected_cash = run_query("SELECT SUM(AmountPaid) as total FROM payments").iloc[0]['total'] or 0
    unpaid_ar = total_sales - collected_cash
    
    # Custom styled KPI Cards
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
            <div class="stat-card">
                <h3>Gross Billings</h3>
                <h2>${total_sales:,.2f}</h2>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class="stat-card">
                <h3>Collected Payments</h3>
                <h2>${collected_cash:,.2f}</h2>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
            <div class="stat-card">
                <h3>Accounts Receivable</h3>
                <h2>${unpaid_ar:,.2f}</h2>
            </div>
        """, unsafe_allow_html=True)
    
    st.write("---")
    
    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("📦 Order Breakdowns by Product")
        prod_breakdown = run_query("""
            SELECT p.ProductName, SUM(oi.Quantity) as "Units Sold", SUM(oi.ItemTotal) as "Product Sales Total ($)"
            FROM order_items oi
            JOIN products p ON oi.ProductID = p.ProductID
            GROUP BY p.ProductName
        """)
        st.table(prod_breakdown)
        
    with col_b:
        st.subheader("🏆 Top Customer Lifetime Value")
        top_spenders = run_query("""
            SELECT c.FullName as Customer, COUNT(o.OrderID) as "Orders Placed", SUM(o.TotalAmount) as "Total Spend ($)"
            FROM orders o
            JOIN customers c ON o.CustomerID = c.CustomerID
            GROUP BY c.FullName
            ORDER BY "Total Spend ($)" DESC
        """)
        st.table(top_spenders)

# --- MODULE 2: CUSTOMERS ---
elif choice == "👥 Manage Customers":
    st.subheader("👥 Customer Database")
    
    # Create Customer
    with st.expander("➕ Register New Customer"):
        name = st.text_input("Full Name")
        phone = st.text_input("Phone Number")
        address = st.text_area("Default Billing/Delivery Address")
        
        if st.button("Add Customer"):
            if name and phone and address:
                execute_db(
                    "INSERT INTO customers (FullName, PhoneNumber, Address) VALUES (?, ?, ?)",
                    (name, phone, address)
                )
                st.success(f"Customer {name} registered successfully!")
                st.rerun()
            else:
                st.error("Please provide all fields.")

    # Read / Search Customer
    st.subheader("Registered Directory")
    search = st.text_input("🔍 Search customer by name:")
    if search:
        df_cust = run_query("SELECT * FROM customers WHERE FullName LIKE ?", (f"%{search}%",))
    else:
        df_cust = run_query("SELECT * FROM customers")
    st.dataframe(df_cust, use_container_width=True)

    # Delete Customer
    if not df_cust.empty:
        st.subheader("❌ Delete a Customer Profile")
        cust_to_delete = st.selectbox("Select profile to remove", df_cust['FullName'].tolist())
        cust_id = df_cust[df_cust['FullName'] == cust_to_delete]['CustomerID'].values[0]
        
        if st.button("Permanently Delete Customer", type="primary"):
            execute_db("DELETE FROM customers WHERE CustomerID = ?", (int(cust_id),))
            st.warning(f"Deleted profile: {cust_to_delete}")
            st.rerun()

# --- MODULE 3: PRODUCTS CATALOG ---
elif choice == "📦 Products Catalog":
    st.subheader("📦 Products Catalog")
    
    with st.expander("➕ Add New Product Type"):
        p_name = st.text_input("Product Name (e.g. 750ml Premium Case)")
        p_price = st.number_input("Unit Price ($)", min_value=0.1, value=10.0, step=0.5)
        if st.button("Add Product"):
            if p_name:
                execute_db("INSERT INTO products (ProductName, UnitPrice) VALUES (?, ?)", (p_name, p_price))
                st.success(f"{p_name} added to catalog!")
                st.rerun()

    st.subheader("Available Inventory Offerings")
    df_prod = run_query("SELECT * FROM products")
    st.table(df_prod)

# --- MODULE 4: ORDERS & DELIVERIES ---
elif choice == "🚚 Manage Orders & Deliveries":
    st.subheader("📝 Logistics Order Processing")
    
    tab1, tab2 = st.tabs(["Place Dynamic Order", "Active Delivery Dispatch"])
    
    with tab1:
        st.subheader("Create a Multi-Item Order")
        customers_df = run_query("SELECT CustomerID, FullName, Address FROM customers")
        products_df = run_query("SELECT ProductID, ProductName, UnitPrice FROM products")
        
        if customers_df.empty or products_df.empty:
            st.warning("Ensure you have at least 1 Customer and 1 Product in the database first!")
        else:
            col1, col2 = st.columns(2)
            with col1:
                cust_name = st.selectbox("Select Customer", customers_df['FullName'].tolist())
                cust_row = customers_df[customers_df['FullName'] == cust_name].iloc[0]
                cust_id = cust_row['CustomerID']
                delivery_address = cust_row['Address']
            with col2:
                prod_name = st.selectbox("Select Main Product Purchased", products_df['ProductName'].tolist())
                prod_row = products_df[products_df['ProductName'] == prod_name].iloc[0]
                prod_id = prod_row['ProductID']
                unit_price = prod_row['UnitPrice']
                
            qty = st.number_input("Purchase Quantity", min_value=1, value=1)
            total_calc = qty * unit_price
            st.write(f"Estimated Line Total: **${total_calc:.2f}**")
            
            if st.button("Process Order"):
                with sqlite3.connect("kay_ice_water.db") as conn:
                    cursor = conn.cursor()
                    cursor.execute("INSERT INTO orders (CustomerID, TotalAmount) VALUES (?, ?)", (int(cust_id), total_calc))
                    order_id = cursor.lastrowid
                    
                    cursor.execute(
                        "INSERT INTO order_items (OrderID, ProductID, Quantity, ItemTotal) VALUES (?, ?, ?, ?)",
                        (order_id, int(prod_id), qty, total_calc)
                    )
                    
                    cursor.execute(
                        "INSERT INTO deliveries (OrderID, DeliveryAddress) VALUES (?, ?)",
                        (order_id, delivery_address)
                    )
                    conn.commit()
                st.success(f"Successfully processed Order #{order_id} & generated a Delivery task!")
                st.rerun()

        st.subheader("System Orders Archive")
        orders_df = run_query("""
            SELECT o.OrderID, o.OrderDate, c.FullName as CustomerName, p.ProductName, oi.Quantity, o.TotalAmount
            FROM orders o
            JOIN customers c ON o.CustomerID = c.CustomerID
            JOIN order_items oi ON o.OrderID = oi.OrderID
            JOIN products p ON oi.ProductID = p.ProductID
        """)
        st.dataframe(orders_df, use_container_width=True)

    with tab2:
        st.subheader("Active Deliveries")
        deliveries_df = run_query("""
            SELECT d.DeliveryID, d.OrderID, c.FullName as CustomerName, d.DeliveryAddress, d.DeliveryDate 
            FROM deliveries d
            JOIN orders o ON d.OrderID = o.OrderID
            JOIN customers c ON o.CustomerID = c.CustomerID
        """)
        st.dataframe(deliveries_df, use_container_width=True)

# --- MODULE 5: PAYMENTS ---
elif choice == "💳 Payments Gate":
    st.subheader("💳 Financial Billing Engine")
    
    st.subheader("Record Incoming Payment")
    unpaid = run_query("""
        SELECT o.OrderID, c.FullName, o.TotalAmount 
        FROM orders o 
        JOIN customers c ON o.CustomerID = c.CustomerID
        WHERE o.OrderID NOT IN (SELECT OrderID FROM payments)
    """)
    
    if unpaid.empty:
        st.success("All placed orders are fully settled.")
    else:
        pending_list = [f"Order #{row['OrderID']} - {row['FullName']} (${row['TotalAmount']})" for idx, row in unpaid.iterrows()]
        selected_opt = st.selectbox("Select Unpaid Order", pending_list)
        sel_order_id = int(selected_opt.split(" ")[1].replace("#", ""))
        sel_amount = unpaid[unpaid['OrderID'] == sel_order_id]['TotalAmount'].values[0]
        
        pay_method = st.selectbox("Payment Method", ["Cash", "Mobile Money", "Bank Transfer"])
        
        if st.button("Settle Invoice"):
            execute_db(
                "INSERT INTO payments (OrderID, PaymentMethod, AmountPaid) VALUES (?, ?, ?)",
                (sel_order_id, pay_method, sel_amount)
            )
            st.success(f"Payment of ${sel_amount:.2f} logged against Order #{sel_order_id}!")
            st.rerun()

    st.subheader("Transactions History Ledger")
    payments_ledger = run_query("""
        SELECT p.PaymentID, p.OrderID, c.FullName as Customer, p.PaymentMethod, p.AmountPaid 
        FROM payments p
        JOIN orders o ON p.OrderID = o.OrderID
        JOIN customers c ON o.CustomerID = c.CustomerID
    """)
    st.dataframe(payments_ledger, use_container_width=True)