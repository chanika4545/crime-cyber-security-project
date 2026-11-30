import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os

# Try MongoDB
try:
    from pymongo import MongoClient
    HAS_PYMONGO = True
except ImportError:
    HAS_PYMONGO = False

# ---------------- CONFIG ----------------
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "cybercrime_db"
COLLECTION_NAME = "records"
DATA_PATH = "cyber-crime-rates.csv"
# ----------------------------------------

# -------- MOCK DB -----------------------
class MockCollection:
    def __init__(self):
        self.data = []

    def insert_many(self, records):
        self.data.extend(records)

    def find(self, *args, **kwargs):
        return self.data

    def count_documents(self, _):
        return len(self.data)

    def insert_one(self, record):
        self.data.append(record)

    def delete_many(self, query):
        self.data = []

class MockDB:
    def __init__(self):
        self.collection = MockCollection()

    def __getitem__(self, name):
        return self.collection

def get_db():
    if HAS_PYMONGO:
        try:
            client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
            client.server_info()
            return client[DB_NAME]
        except:
            print("MongoDB not running → using fallback")
            return MockDB()
    return MockDB()

# -------- INIT DB -----------------------
def init_db(force_reload=False):
    db = get_db()
    col = db[COLLECTION_NAME]

    if force_reload:
        col.delete_many({})

    if col.count_documents({}) == 0:
        if not os.path.exists(DATA_PATH):
            messagebox.showerror("Error", f"CSV not found:\n{DATA_PATH}")
            return

        df = pd.read_csv(DATA_PATH)
        df.columns = [c.strip().replace(' ', '_') for c in df.columns]

        col.insert_many(df.to_dict('records'))
        print("Data loaded into DB")

# -------- GUI ---------------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Cyber Crime Data Explorer")
        self.geometry("1100x700")

        self.current_df = pd.DataFrame()

        self.create_ui()
        init_db()
        self.load_data()

    def create_ui(self):
        top = ttk.Frame(self)
        top.pack(fill='x', padx=10, pady=5)

        ttk.Button(top, text="Load CSV", command=self.load_csv).pack(side='left', padx=5)
        ttk.Button(top, text="Refresh", command=self.load_data).pack(side='left', padx=5)
        ttk.Button(top, text="Show Plot", command=self.show_plot).pack(side='left', padx=5)

        mid = ttk.Frame(self)
        mid.pack(fill='both', expand=True)

        self.tree = ttk.Treeview(mid, show='headings')
        self.tree.pack(fill='both', expand=True)

        bottom = ttk.Frame(self)
        bottom.pack(fill='both', expand=True)

        self.fig, self.ax = plt.subplots()
        self.canvas = FigureCanvasTkAgg(self.fig, master=bottom)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)

    def load_csv(self):
        global DATA_PATH

        path = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if not path:
            return

        DATA_PATH = path
        init_db(force_reload=True)
        self.load_data()

        messagebox.showinfo("Success", "CSV Loaded Successfully")

    def load_data(self):
        db = get_db()
        col = db[COLLECTION_NAME]

        data = list(col.find())

        self.current_df = pd.DataFrame(data) if data else pd.DataFrame()

        self.populate_table()
        self.show_plot()

    def populate_table(self):
        self.tree.delete(*self.tree.get_children())

        if self.current_df.empty:
            return

        cols = list(self.current_df.columns)
        self.tree["columns"] = cols

        for col in cols:
            self.tree.heading(col, text=col)

        for _, row in self.current_df.iterrows():
            self.tree.insert("", "end", values=list(row))

    # -------- FINAL FIXED PLOT -----------
    def show_plot(self):
        self.ax.clear()

        if self.current_df.empty:
            self.ax.text(0.5, 0.5, "No data available", ha='center')
            self.canvas.draw()
            return

        df = self.current_df.copy()

        # Use correct state column
        state_col = "State" if "State" in df.columns else df.columns[1]

        # Convert numeric columns (skip _id + State)
        for col in df.columns:
            if col not in ["_id", state_col]:
                df[col] = pd.to_numeric(df[col], errors='coerce')

        # DO NOT delete data
        df = df.fillna(0)

        numeric_cols = df.select_dtypes(include=[np.number]).columns

        if len(numeric_cols) == 0:
            self.ax.text(0.5, 0.5, "No numeric data", ha='center')
            self.canvas.draw()
            return

        df["Total"] = df[numeric_cols].sum(axis=1)

        top = df[[state_col, "Total"]]\
            .sort_values("Total", ascending=False)\
            .head(10)

        print(top)  # debug once

        self.ax.barh(top[state_col].astype(str), top["Total"].astype(float))
        self.ax.set_title("Top 10 Cyber Crime States")
        self.ax.invert_yaxis()

        self.canvas.draw()

# -------- RUN ---------------------------
if __name__ == "__main__":
    app = App()
    app.mainloop()