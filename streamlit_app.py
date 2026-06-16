import math
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="RK4 Calculator", layout="centered")

def clean_expr(expr):
    return expr.replace("^", "**")

def make_function(expr):
    expr = clean_expr(expr)
    allowed = {
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "exp": math.exp, "log": math.log, "sqrt": math.sqrt,
        "pi": math.pi, "e": math.e, "abs": abs,
        "math": math, "np": np
    }

    def f(x, y):
        local_vars = allowed.copy()
        local_vars.update({"x": x, "y": y, "t": x, "v": y})
        return eval(expr, {"__builtins__": {}}, local_vars)

    return f

def make_exact_function(expr):
    if expr.strip() == "":
        return None

    expr = clean_expr(expr)
    allowed = {
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "exp": math.exp, "log": math.log, "sqrt": math.sqrt,
        "pi": math.pi, "e": math.e, "abs": abs,
        "math": math, "np": np
    }

    def exact(x):
        local_vars = allowed.copy()
        local_vars.update({"x": x, "t": x})
        return eval(expr, {"__builtins__": {}}, local_vars)

    return exact

def parse_show_at(text):
    if text.strip() == "":
        return None
    return [float(value.strip()) for value in text.split(",")]

def rk4(f, x0, y0, x_end, h, exact=None, show_at=None, digits=5):
    x = x0
    y = y0
    homework_rows = []
    step_rows = []

    n = round((x_end - x0) / h)

    for i in range(n):
        k1 = f(x, y)
        k2 = f(x + h / 2, y + (h / 2) * k1)
        k3 = f(x + h / 2, y + (h / 2) * k2)
        k4 = f(x + h, y + h * k3)

        y_next = y + (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4)
        x_next = x + h

        step_rows.append({
            "step": i + 1,
            "x_n or t_n": x,
            "y_n or v_n": y,
            "k1": k1,
            "k2": k2,
            "k3": k3,
            "k4": k4,
            "x_next or t_next": x_next,
            "y_next or v_next": y_next
        })

        row = {
            "x or t": x_next,
            "RK4 approximation": y_next
        }

        if exact is not None:
            actual_value = exact(x_next)
            row["actual solution"] = actual_value
            row["absolute error"] = abs(actual_value - y_next)

        homework_rows.append(row)

        x = x_next
        y = y_next

    homework_table = pd.DataFrame(homework_rows)
    step_table = pd.DataFrame(step_rows)

    if show_at is not None:
        show_at_rounded = [round(value, 10) for value in show_at]
        homework_table = homework_table[
            homework_table["x or t"].round(10).isin(show_at_rounded)
        ]

    return homework_table.round(digits), step_table.round(digits)

st.title("Runge-Kutta Method Calculator")

st.markdown("""
This calculator uses the fourth-order Runge-Kutta method to approximate solutions to

$$y' = f(x,y), \\qquad y(x_0)=y_0.$$

Example:

$$y'=-y, \\quad y(0)=3, \\quad [0,0.5], \\quad h=0.25$$

Fill in:

- `y' = -y`
- `Starting x/t = 0`
- `Starting y/v = 3`
- `End x/t = 0.5`
- `Step size = 0.25`
- `Exact solution = 3*e^(-x)`
- `Show at = 0.25, 0.5`

Use `*` for multiplication, like `6*x`, not `6x`. You can use `^` or `**` for powers.
""")

with st.form("rk4_form"):
    st.subheader("1. Differential Equation")
    equation = st.text_input("y' =", value="-y")

    st.subheader("2. Initial Condition")
    col1, col2 = st.columns(2)
    with col1:
        x0 = st.number_input("Starting x/t", value=0.0)
    with col2:
        y0 = st.number_input("Starting y/v", value=3.0)

    st.subheader("3. Interval and Step Size")
    col3, col4 = st.columns(2)
    with col3:
        x_end = st.number_input("End x/t", value=0.5)
    with col4:
        h = st.number_input("Step size", value=0.25, min_value=0.000001)

    st.subheader("4. Output Options")
    exact_text = st.text_input("Exact solution, optional", value="3*e^(-x)")
    show_at_text = st.text_input("Show at these x/t values", value="0.25, 0.5")
    digits = st.number_input("Round to", value=5, min_value=0, max_value=12, step=1)
    show_steps = st.checkbox("Show RK4 steps", value=True)

    submitted = st.form_submit_button("Run RK4")

if submitted:
    try:
        f = make_function(equation)
        exact = make_exact_function(exact_text)
        show_at = parse_show_at(show_at_text)

        homework_table, step_table = rk4(
            f=f,
            x0=x0,
            y0=y0,
            x_end=x_end,
            h=h,
            exact=exact,
            show_at=show_at,
            digits=int(digits)
        )

        st.subheader("Table")
        st.dataframe(homework_table, use_container_width=True)

        csv = homework_table.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download table as CSV",
            data=csv,
            file_name="rk4_homework_table.csv",
            mime="text/csv"
        )

        if show_steps:
            st.subheader("RK4 Steps")
            st.dataframe(step_table, use_container_width=True)

    except Exception as error:
        st.error("Something went wrong. Check your inputs.")
        st.code("""
Examples:
-y
y - 6*x - 2
32 - 2*v
-0.05*v - 9.8
3*e^(-x)
8 + 6*x - e^x
        """)
        st.write(error)