# Runge-Kutta 4 (RK4) Calculator

A Streamlit web application for approximating solutions to first-order differential equations using the fourth-order Runge-Kutta method.

## Live App
https://rk4-calculator.streamlit.app/

## Screenshot
<img width="670" height="817" alt="image" src="https://github.com/user-attachments/assets/613598bf-2fd3-4da0-90d3-56e3e6eade39" />

## Features

- Solve initial value problems of the form
$$y' = f(x,y), \qquad y(x_0)=y_0$$

- Enter equations directly using:
  - `x` and `y`
  - or `t` and `v`

- Optional exact solution comparison
- Automatic error calculation
- Detailed RK4 step table (`k1`, `k2`, `k3`, `k4`)
- Clean output table
- CSV export

## Example

Problem:

$$y' = -y, \qquad y(0)=3$$

on the interval

$$[0,0.5]$$

with

$$h=0.25$$

Input:

- Equation: `-y`
- Starting x/t: `0`
- Starting y/v: `3`
- End x/t: `0.5`
- Step size: `0.25`
- Exact solution: `3*e^(-x)`
- Show at: `0.25, 0.5`

### Output
<img width="692" height="402" alt="image" src="https://github.com/user-attachments/assets/9cf41102-e867-42c9-81e1-aa8b410b3694" />
