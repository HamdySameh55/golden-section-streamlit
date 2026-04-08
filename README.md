# Golden Section Search Interactive App

Interactive **Streamlit** app to find the **minimum or maximum** of a function using the **Golden Section Search** method.

---

## 🔹 Overview

The Golden Section Search is a **numerical optimization method** used to find the extremum (minimum or maximum) of a unimodal function. This app lets you:

- Input any function of `x` using `numpy` functions.
- Set the lower (`xl`) and upper (`xu`) bounds and tolerance (`e`).
- Choose to find either the **Minimum** or **Maximum**.
- See **interactive plots** showing the function and search points.
- Get a **table of iteration values** and download them as CSV.

---

## 🛠 Features

- **Custom function input** (using `numpy` syntax, e.g., `np.sin(x) + np.cos(x)`).
- **Iteration table** showing `xl`, `xu`, `x1`, `x2`, `f(x1)`, `f(x2)`.
- **Interactive plot** with points for each iteration.
- **Downloadable CSV** of all iterations.
- **Minimum/Maximum selection**.
- **Pause animation** option for step-by-step visualization.

---

## 🚀 How to Run

1. **Clone the repository**:

```bash
git clone https://github.com/HamdySameh55/golden-section-streamlit.git
cd golden-section-streamlit
pip install streamlit numpy pandas plotly
streamlit run golden_section_app.py
