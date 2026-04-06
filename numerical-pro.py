import tkinter as tk
from tkinter import ttk
import numpy as np
import math

# =====================
# Root Methods
# =====================

def bisection(f, a, b, tol=1e-6):
    if f(a) * f(b) >= 0:
        return "Invalid Interval"
    for i in range(100):
        c = (a + b) / 2
        if abs(f(c)) < tol:
            return f"Root ≈ {c}\nIterations = {i+1}"
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return c

def false_position(f, a, b, tol=1e-6):
    if f(a) * f(b) >= 0:
        return "Invalid Interval"
    for i in range(100):
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        if abs(f(c)) < tol:
            return f"Root ≈ {c}\nIterations = {i+1}"
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return c

def newton(f, x0, tol=1e-6):
    for i in range(100):
        df = (f(x0 + 1e-6) - f(x0)) / 1e-6
        if df == 0:
            return "Derivative Zero"
        x1 = x0 - f(x0) / df
        if abs(x1 - x0) < tol:
            return f"Root ≈ {x1}\nIterations = {i+1}"
        x0 = x1
    return x1

def secant(f, x0, x1, tol=1e-6):
    for i in range(100):
        if f(x1) - f(x0) == 0:
            return "Division by zero"
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        if abs(x2 - x1) < tol:
            return f"Root ≈ {x2}\nIterations = {i+1}"
        x0 = x1
        x1 = x2
    return x2

# =====================
# Linear Methods
# =====================

def jacobi(A, b, tol=1e-6):
    n = len(A)
    x = np.zeros(n)
    for k in range(100):
        x_new = np.zeros(n)
        for i in range(n):
            s = sum(A[i][j] * x[j] for j in range(n) if j != i)
            x_new[i] = (b[i] - s) / A[i][i]
        if np.linalg.norm(x_new - x) < tol:
            return f"Solution = {x_new}\nIterations = {k+1}"
        x = x_new
    return x

def gauss_seidel(A, b, tol=1e-6):
    n = len(A)
    x = np.zeros(n)
    for k in range(100):
        x_old = x.copy()
        for i in range(n):
            s1 = sum(A[i][j] * x[j] for j in range(i))
            s2 = sum(A[i][j] * x_old[j] for j in range(i + 1, n))
            x[i] = (b[i] - s1 - s2) / A[i][i]
        if np.linalg.norm(x - x_old) < tol:
            return f"Solution = {x}\nIterations = {k+1}"
    return x

# =====================
# GUI Logic
# =====================

def calculate():
    method = method_box.get()
    try:
        if method in ["Bisection", "False Position"]:
            func = function_entry.get().replace('^', '**')
            f = lambda x: eval(func, {"x": x, "np": np, "math": math})
            a = float(a_entry.get())
            b = float(b_entry.get())
            if method == "Bisection":
                result = bisection(f, a, b)
            else:
                result = false_position(f, a, b)
        elif method == "Newton":
            func = function_entry.get().replace('^', '**')
            f = lambda x: eval(func, {"x": x, "np": np, "math": math})
            x0 = float(x0_entry.get())
            result = newton(f, x0)
        elif method == "Secant":
            func = function_entry.get().replace('^', '**')
            f = lambda x: eval(func, {"x": x, "np": np, "math": math})
            x0 = float(x0_entry.get())
            x1 = float(x1_entry.get())
            result = secant(f, x0, x1)
        elif method in ["Jacobi", "Gauss-Seidel"]:
            A = np.array(eval(matrix_entry.get()))
            b_vec = np.array(eval(vector_entry.get()))
            if method == "Jacobi":
                result = jacobi(A, b_vec)
            else:
                result = gauss_seidel(A, b_vec)
        result_label.config(text=result)
    except Exception as e:
        result_label.config(text=f"Error: {str(e)}")

# =====================
# GUI Design
# =====================

window = tk.Tk()
window.title("Numerical Methods Calculator")
window.geometry("500x600")

title = tk.Label(window, text="Numerical Methods Calculator", font=("Arial", 16))
title.pack(pady=10)

# Method
tk.Label(window, text="Choose Method").pack()
method_box = ttk.Combobox(window, width=30)
method_box["values"] = (
    "Bisection",
    "False Position",
    "Newton",
    "Secant",
    "Jacobi",
    "Gauss-Seidel"
)
method_box.pack(pady=5)

# Function
tk.Label(window, text="Function f(x) (e.g., x**2 - 4)").pack()
function_entry = tk.Entry(window, width=30)
function_entry.pack()

# a and b for Bisection and False Position
tk.Label(window, text="a (start interval)").pack()
a_entry = tk.Entry(window, width=30)
a_entry.pack()

tk.Label(window, text="b (end interval)").pack()
b_entry = tk.Entry(window, width=30)
b_entry.pack()

# x0 for Newton
tk.Label(window, text="x0 (initial guess for Newton)").pack()
x0_entry = tk.Entry(window, width=30)
x0_entry.pack()

# x1 for Secant
tk.Label(window, text="x1 (second guess for Secant)").pack()
x1_entry = tk.Entry(window, width=30)
x1_entry.pack()

# Matrix
tk.Label(window, text="Matrix A (e.g., [[4,1],[1,3]])").pack()
matrix_entry = tk.Entry(window, width=40)
matrix_entry.pack()

tk.Label(window, text="Vector b (e.g., [1,2])").pack()
vector_entry = tk.Entry(window, width=40)
vector_entry.pack()

# Button
tk.Button(window, text="Calculate", command=calculate, width=20).pack(pady=15)

# Result
result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack()

window.mainloop()
