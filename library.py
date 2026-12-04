
import tkinter as tk
from tkinter import messagebox
import time

# Main window
root = tk.Tk()
root.title("Library Book Search Visualizer")
root.geometry("950x650")
root.configure(bg="#F2F6FC")

books = list(range(1001, 1021))
boxes = []

# Theme colours
BG = "#F2F6FC"
DARK = "#1E3A5F"
BOX = "#DCE6F1"

# Title
title = tk.Label(
    root,
    text="LIBRARY BOOK SEARCH VISUALIZER",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=DARK
)
title.pack(pady=15)

# Input area
frame = tk.Frame(root, bg=BG)
frame.pack(pady=10)

tk.Label(
    frame, text="Enter Accession Number:",
    font=("Arial", 13),
    bg=BG, fg=DARK
).pack(side="left", padx=5)

entry = tk.Entry(
    frame, font=("Arial", 14), width=10,
    bg="white", fg="black"
)
entry.pack(side="left", padx=5)

# Book display
book_frame = tk.Frame(root, bg=BG)
book_frame.pack(pady=20)

# Create book boxes
for i, num in enumerate(books):
    box = tk.Label(
        book_frame,
        text=str(num),
        width=7,
        height=2,
        font=("Arial", 10, "bold"),
        bg=BOX,
        fg="black",
        relief="solid"
    )
    box.grid(row=i // 5, column=i % 5, padx=5, pady=7)
    boxes.append(box)

# Result
result = tk.Label(
    root,
    text="Enter a book number and select an algorithm",
    font=("Arial", 13),
    bg=BG,
    fg=DARK
)
result.pack(pady=15)

# Information
info = tk.Label(
    root,
    text="Comparisons: 0 | Time: 0 seconds",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg="#1565C0"
)
info.pack(pady=10)


def reset():
    for box in boxes:
        box.config(bg=BOX, fg="black")

    result.config(text="Searching...")
    info.config(text="Comparisons: 0 | Time: 0 seconds")


def linear_search():
    reset()

    try:
        key = int(entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")
        return

    if key not in books:
        messagebox.showinfo("Result", "Book not found!")
        return

    start = time.perf_counter()
    count = 0

    def step(i):
        nonlocal count

        if i >= len(books):
            return

        count += 1
        boxes[i].config(bg="orange")
        root.update_idletasks()

        if books[i] == key:
            end = time.perf_counter()
            boxes[i].config(bg="#4CAF50")
            result.config(text="Book Found using Linear Search!")
            info.config(
                text=f"Comparisons: {count} | Time: {(end-start):.8f} seconds"
            )
            return

        info.config(text=f"Comparisons: {count} | Searching...")
        root.after(250, lambda: step(i + 1))

    step(0)


def binary_search():
    reset()

    try:
        key = int(entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")
        return

    if key not in books:
        messagebox.showinfo("Result", "Book not found!")
        return

    start = time.perf_counter()
    count = 0

    def step(low, high):
        nonlocal count

        if low > high:
            result.config(text="Book Not Found!")
            return

        mid = (low + high) // 2
        count += 1

        for box in boxes:
            box.config(bg=BOX)

        boxes[mid].config(bg="orange")
        root.update_idletasks()

        if books[mid] == key:
            end = time.perf_counter()
            boxes[mid].config(bg="#4CAF50")
            result.config(text="Book Found using Binary Search!")
            info.config(
                text=f"Comparisons: {count} | Time: {(end-start):.8f} seconds"
            )

        elif books[mid] < key:
            info.config(
                text=f"Comparisons: {count} | Searching right half"
            )
            root.after(700, lambda: step(mid + 1, high))

        else:
            info.config(
                text=f"Comparisons: {count} | Searching left half"
            )
            root.after(700, lambda: step(low, mid - 1))

    step(0, len(books) - 1)


# Buttons
button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=20)

tk.Button(
    button_frame,
    text="Linear Search",
    command=linear_search,
    bg="#FFB74D",
    fg="black",
    font=("Arial", 13, "bold"),
    width=16
).grid(row=0, column=0, padx=15)

tk.Button(
    button_frame,
    text="Binary Search",
    command=binary_search,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 13, "bold"),
    width=16
).grid(row=0, column=1, padx=15)

tk.Button(
    button_frame,
    text="Reset",
    command=reset,
    bg="#90CAF9",
    fg="black",
    font=("Arial", 13, "bold"),
    width=12
).grid(row=0, column=2, padx=15)

# Legend
legend = tk.Label(
    root,
    text="Orange = Checking   Green = Book Found   Grey = Not Checked",
    font=("Arial", 11),
    bg=BG,
    fg=DARK
)
legend.pack(pady=10)

root.mainloop()
