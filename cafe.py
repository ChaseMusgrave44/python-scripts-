import tkinter as tk
from tkinter import messagebox

# Initial data (tuples are immutable)
cookie_items = ("Chocolate Chip", "Oatmeal Raisin", "Sugar Cookie", "Macadamia Nut", "Snickerdoodle")
cookie_prices = (1.99, 1.49, 1.29, 2.09, 1.59)


def update_display():
    """Clears and updates the main display with current cookies and prices."""
    # Enable editing the text box to insert text, then disable
    receipt_text.config(state=tk.NORMAL)
    receipt_text.delete(1.0, tk.END)  # Clear current content
    receipt_text.insert(tk.END, "--- Rose State Café Menu ---\n")
    for item, price in zip(cookie_items, cookie_prices):
        receipt_text.insert(tk.END, f"* {item}: ${price:.2f}\n")
    receipt_text.insert(tk.END, "--------------------------\n")
    receipt_text.config(state=tk.DISABLED)  # Disable editing by user


def add_new_item():
    """Handles adding a new cookie and price from user input."""
    global cookie_items, cookie_prices
    new_cookie = entry_cookie.get().strip()
    price_str = entry_price.get().strip()

    if not new_cookie or not price_str:
        messagebox.showwarning("Input Error", "Please enter both a cookie name and a price.")
        return

    try:
        new_price = float(price_str)
        if new_price <= 0:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Input Error", "Please enter a valid positive number for the price.")
        return

    # Create new tuples by concatenation
    cookie_items += (new_cookie,)
    cookie_prices += (new_price,)

    # Update the display and show a "receipt"
    update_display()

    # Enable editing the text box to append the receipt, then disable
    receipt_text.config(state=tk.NORMAL)
    receipt_text.insert(tk.END, f"\nRECEIPT:\nAdded '{new_cookie}' at ${new_price:.2f} to the menu.\n")
    receipt_text.config(state=tk.DISABLED)

    # Clear input fields after submission
    entry_cookie.delete(0, tk.END)
    entry_price.delete(0, tk.END)


# Set up the main application window
root = tk.Tk()
root.title("Rose State Café Menu Management")
root.geometry("400x500")

# Frame for displaying the menu
menu_frame = tk.Frame(root, pady=10)
menu_frame.pack(fill=tk.BOTH, expand=True)

# Multi-line Text box for displaying menu and receipt
# use a Text widget for multiline output
receipt_text = tk.Text(menu_frame, wrap=tk.WORD, padx=5, pady=5, bg="light gray", state=tk.DISABLED)
receipt_text.pack(fill=tk.BOTH, expand=True)

# Initial display of items
update_display()

# Frame for user input
input_frame = tk.Frame(root, padx=10, pady=10)
input_frame.pack(fill=tk.X)

# Cookie input
tk.Label(input_frame, text="New Cookie Name:").grid(row=0, column=0, sticky=tk.W, pady=5)
entry_cookie = tk.Entry(input_frame, width=30)
entry_cookie.grid(row=0, column=1, pady=5)

# Price input
tk.Label(input_frame, text="Price ($):").grid(row=1, column=0, sticky=tk.W, pady=5)
entry_price = tk.Entry(input_frame, width=30)
entry_price.grid(row=1, column=1, pady=5)

# Add button
add_button = tk.Button(root, text="Add New Cookie to Menu", command=add_new_item)
add_button.pack(pady=10)

# Start the GUI event loop
root.mainloop()

