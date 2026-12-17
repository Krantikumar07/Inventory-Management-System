        con.commit()

        show_items()
        messagebox.showinfo("Success", "Item Deleted")

    except (IndexError, tk.TclError):
        messagebox.showwarning("Warning", "Select an item first")


# Clear input fields
def clear():
    name_entry.delete(0, tk.END)
    qty_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)


# Main window
root = tk.Tk()
root.title("Inventory Management System")
root.geometry("650x550")
root.config(bg="#eaf0f6")

# Heading
tk.Label(
    root,
    text="Inventory Management System",
    font=("Arial", 20, "bold"),
    bg="#172b4d",
    fg="white",
    pady=15
).pack(fill="x")

# Input section
frame = tk.Frame(root, bg="#eaf0f6")
frame.pack(pady=20)

tk.Label(frame, text="Item Name", bg="#eaf0f6").grid(
    row=0, column=0, pady=8
)
name_entry = tk.Entry(frame, width=30)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Quantity", bg="#eaf0f6").grid(
    row=1, column=0, pady=8
)
qty_entry = tk.Entry(frame, width=30)
qty_entry.grid(row=1, column=1)

tk.Label(frame, text="Price", bg="#eaf0f6").grid(
    row=2, column=0, pady=8
)
price_entry = tk.Entry(frame, width=30)
price_entry.grid(row=2, column=1)

# Buttons
tk.Button(
    frame, text="Add Item", width=15,
    command=add_item, bg="green", fg="white"
).grid(row=3, column=0, pady=15)

tk.Button(
    frame, text="Show Items", width=15,
    command=show_items
).grid(row=3, column=1)

tk.Button(
    frame, text="Delete Item", width=15,
    command=delete_item, bg="red", fg="white"
).grid(row=4, column=0, pady=5)

tk.Button(
    frame, text="Clear", width=15,
    command=clear
).grid(row=4, column=1)

# Item list
listbox = tk.Listbox(root, width=75, height=12)
listbox.pack(pady=15)

# Show saved records when application starts
show_items()

root.mainloop()

# Close database connection when the application exits
con.close()
