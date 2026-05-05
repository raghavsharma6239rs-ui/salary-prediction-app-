# app.py

import tkinter as tk
from model import predict_linear, predict_polynomial

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt


def predict_salary():
    try:
        years = float(entry.get())

        # Get both predictions
        linear_result = predict_linear(years)
        poly_result = predict_polynomial(years)

        # Show results
        result_label.config(
            text=f"Linear: ₹{linear_result:.2f}\nPolynomial: ₹{poly_result:.2f}"
        )

        show_graph(years)

    except:
        result_label.config(text="Enter a valid number")


def show_graph(input_year):
    years = list(range(1, 11))

    linear_preds = [predict_linear(y) for y in years]
    poly_preds = [predict_polynomial(y) for y in years]

    fig, ax = plt.subplots()

    ax.plot(years, linear_preds, label="Linear", color="red")
    ax.plot(years, poly_preds, label="Polynomial", color="green")

    # Highlight user input point
    ax.scatter(input_year, predict_linear(input_year), color="blue", s=80, label="Your Input")

    ax.set_title("Salary Prediction Comparison")
    ax.set_xlabel("Years of Experience")
    ax.set_ylabel("Salary")
    ax.legend()

    # Clear previous graph (important)
    for widget in graph_frame.winfo_children():
        widget.destroy()

    canvas = FigureCanvasTkAgg(fig, master=graph_frame)
    canvas.draw()
    canvas.get_tk_widget().pack()


# -------- UI --------

root = tk.Tk()
root.title("Salary Predictor")
root.geometry("400x500")
root.configure(bg="#1e1e2f")

tk.Label(root, text="Salary Predictor", font=("Arial", 16, "bold"),
         bg="#1e1e2f", fg="white").pack(pady=10)

tk.Label(root, text="Enter Years of Experience",
         bg="#1e1e2f", fg="white").pack()

entry = tk.Entry(root, justify="center")
entry.pack(pady=5)

tk.Button(root, text="Predict", command=predict_salary,
          bg="#4CAF50", fg="white").pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12),
                        bg="#1e1e2f", fg="white")
result_label.pack(pady=10)

# Graph container
graph_frame = tk.Frame(root, bg="#1e1e2f")
graph_frame.pack(pady=10)

root.mainloop()