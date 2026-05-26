import tkinter as tk
from tkinter import ttk, messagebox
import json

def load_books():
    try:
        with open("library.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_books(books):
    with open("library.json", "w") as file:
        json.dump(books, file)


def add_book():
    title = entry_title.get()
    author = entry_author.get()
    year = entry_year.get()
    if title and author and year:
        books.append({"title": title, "author": author, "year": year, "borrowed": False})
        save_books(books)
        messagebox.showinfo("Success", "Book added successfully!")
        entry_title.delete(0, tk.END)
        entry_author.delete(0, tk.END)
        entry_year.delete(0, tk.END)
        show_books()
    else:
        messagebox.showwarning("Error", "Please fill in all fields!")

def show_books():
    for row in tree.get_children():
        tree.delete(row)
    for book in books:
        status = "Borrowed" if book["borrowed"] else "Available"
        tree.insert("", tk.END, values=(book['title'], book['author'], book['year'], status))

def search_book():
    query = entry_search.get().lower()
    for row in tree.get_children():
        tree.delete(row)
    for book in books:
        if query in book["title"].lower() or query in book["author"].lower():
            status = "Borrowed" if book["borrowed"] else "Available"
            tree.insert("", tk.END, values=(book['title'], book['author'], book['year'], status))

root = tk.Tk()
root.title("Virtual Library")
root.geometry("600x400")
root.configure(bg="#f0f4f7")

style = ttk.Style()
style.configure("Treeview", font=("Arial", 11))
style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#4a90e2", foreground="white")

books = load_books()

frame_add = tk.LabelFrame(root, text="Add Book", bg="#f0f4f7", font=("Arial", 12, "bold"))
frame_add.pack(fill="x", padx=10, pady=5)

tk.Label(frame_add, text="Title:", bg="#f0f4f7").grid(row=0, column=0, padx=5, pady=5)
entry_title = tk.Entry(frame_add)
entry_title.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_add, text="Author:", bg="#f0f4f7").grid(row=1, column=0, padx=5, pady=5)
entry_author = tk.Entry(frame_add)
entry_author.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_add, text="Year:", bg="#f0f4f7").grid(row=2, column=0, padx=5, pady=5)
entry_year = tk.Entry(frame_add)
entry_year.grid(row=2, column=1, padx=5, pady=5)

ttk.Button(frame_add, text="Add Book", command=add_book).grid(row=3, column=0, columnspan=2, pady=10)

frame_search = tk.LabelFrame(root, text="Search Book", bg="#f0f4f7", font=("Arial", 12, "bold"))
frame_search.pack(fill="x", padx=10, pady=5)

entry_search = tk.Entry(frame_search, width=30)
entry_search.grid(row=0, column=0, padx=5, pady=5)
ttk.Button(frame_search, text="Search", command=search_book).grid(row=0, column=1, padx=5, pady=5)

columns = ("Title", "Author", "Year", "Status")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=140)
tree.pack(fill="both", expand=True, padx=10, pady=10)

show_books()

root.mainloop()