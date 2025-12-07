# 24f2009283@ds.study.iitm.ac.in
# Marimo reactive notebook demonstrating variable dependency + interactivity

import marimo

app = marimo.App()

# -------------------------
# CELL 1: Data and UI Setup
# -------------------------
# This cell defines:
# - a slider widget controlling number of points
# - a base dataset (x-values)
# Other cells depend on these variables.

@app.cell
def __(mo):
    slider = mo.ui.slider(start=10, stop=200, value=50, label="Number of data points")
    slider
    x = list(range(1, 201))  # full dataset
    return slider, x


# --------------------------------
# CELL 2: Dependent Computations
# --------------------------------
# This cell depends on:
# - slider (from Cell 1)
# - x (from Cell 1)
#
# It computes a truncated dataset and a transformed variable `y`.
# Whenever the slider changes, this entire cell automatically recomputes.

@app.cell
def __(slider, x):
    n = slider.value
    x_subset = x[:n]                      # first n data points
    y = [xi ** 0.5 for xi in x_subset]    # relationship: y = sqrt(x)
    return n, x_subset, y


# --------------------------------
# CELL 3: Dynamic Markdown Output
# --------------------------------
# This cell depends on:
# - n (from Cell 2)
# It produces updated Markdown every time `n` changes.

@app.cell
def __(mo, n):
    mo.md(f"""
    ## 📊 Interactive Data Analysis

    You selected **{n} data points** using the slider.

    The relationship shown is:

    - **x** = index values  
    - **y = √x**

    The notebook recomputes automatically when the slider moves.
    """)
    return


# --------------------------------
# CELL 4: Visualization
# --------------------------------
# This cell depends on:
# - x_subset (from Cell 2)
# - y (from Cell 2)
#
# This ensures the plot updates reactively.

@app.cell
def __(x_subset, y):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    ax.plot(x_subset, y, marker="o", linestyle="none")
    ax.set_title("y = sqrt(x)")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    fig
    return fig, ax


if __name__ == "__main__":
    app.run()
