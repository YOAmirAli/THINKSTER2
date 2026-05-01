import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# ---------------- FUNCTIONS ---------------- #

def generate_receipt():
    name = entry_name.get()
    contact = entry_contact.get()
    item = entry_item.get()
    
    try:
        price = float(entry_price.get())
        quantity = int(entry_quantity.get())
        discount = float(entry_discount.get())
    except:
        messagebox.showerror("Error", "Price, Quantity, Discount must be numeric!")
        return

    # Validation
    if name == "" or contact == "" or item == "":
        messagebox.showerror("Error", "All fields are required!")
        return
    
    if not contact.isdigit():
        messagebox.showerror("Error", "Contact must be digits only!")
        return

    if discount < 0:
        messagebox.showerror("Error", "Discount cannot be negative!")
        return

    # ---- AI RULE (IMPORTANT FOR LAB) ----
    if quantity >= 5:
        discount += 5   # auto 5% extra discount

    subtotal = price * quantity
    discount_amount = subtotal * (discount / 100)
    total = subtotal - discount_amount

    # Receipt
    receipt = f"""
    CAFE BILL RECEIPT
    -----------------------------
    Date: {datetime.now().strftime("%d-%m-%Y %H:%M")}
    
    Customer: {name}
    Contact: {contact}
    
    Item: {item}
    Price: Rs. {price}
    Quantity: {quantity}
    
    Subtotal: Rs. {subtotal:.2f}
    Discount: {discount:.2f}%
    Discount Amount: Rs. {discount_amount:.2f}
    
    TOTAL: Rs. {total:.2f}
    
    Thank You! ☕
    """

    text_receipt.delete("1.0", tk.END)
    text_receipt.insert(tk.END, receipt)


def clear_fields():
    entry_name.delete(0, tk.END)
    entry_contact.delete(0, tk.END)
    entry_item.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_quantity.delete(0, tk.END)
    entry_discount.delete(0, tk.END)
    text_receipt.delete("1.0", tk.END)


def exit_app():
    if messagebox.askyesno("Exit", "Are you sure?"):
        root.destroy()


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Cafe Billing System")
root.geometry("500x600")

# Labels + Entries
tk.Label(root, text="Customer Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Contact Number").pack()
entry_contact = tk.Entry(root)
entry_contact.pack()

tk.Label(root, text="Item").pack()
entry_item = tk.Entry(root)
entry_item.pack()

tk.Label(root, text="Price").pack()
entry_price = tk.Entry(root)
entry_price.pack()

tk.Label(root, text="Quantity").pack()
entry_quantity = tk.Entry(root)
entry_quantity.pack()

tk.Label(root, text="Discount (%)").pack()
entry_discount = tk.Entry(root)
entry_discount.pack()

# Buttons
tk.Button(root, text="Generate Receipt", command=generate_receipt, bg="blue", fg="white").pack(pady=5)
tk.Button(root, text="Clear", command=clear_fields).pack(pady=5)
tk.Button(root, text="Exit", command=exit_app, bg="red", fg="white").pack(pady=5)

# Receipt box
text_receipt = tk.Text(root, height=15, width=50)
text_receipt.pack()

root.mainloop()