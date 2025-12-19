import tkinter as tk
from math import pow

def calculate():
    p = float(principal.get())
    t = float(time.get())
    r = float(rate.get())
    si = (p * t * r) / 100
    ci = p * pow((1 + r / 100), t) - p
    simple_result.config(text=f"Simple Interest: {si:.2f}")
    compound_result.config(text=f"Compound Interest: {ci:.2f}")

root = tk.Tk()
root.title("Interest Calculator")
root.geometry("350x300")

tk.Label(root, text="Principal Amount").pack()
principal = tk.Entry(root)
principal.pack()

tk.Label(root, text="Time Period (years)").pack()
time = tk.Entry(root)
time.pack()

tk.Label(root, text="Rate of Interest (%)").pack()
rate = tk.Entry(root)
rate.pack()

tk.Button(root, text="Calculate", command=calculate).pack(pady=10)

simple_result = tk.Label(root, text="Simple Interest: ")
simple_result.pack()

compound_result = tk.Label(root, text="Compound Interest: ")
compound_result.pack()

root.mainloop()
