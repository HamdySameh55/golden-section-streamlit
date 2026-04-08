import streamlit as st
import numpy as np
import plotly.graph_objects as go
import pandas as pd
import time

# -------------------------
# صفحة وإعدادات
# -------------------------
st.set_page_config(page_title="Golden Section Search 🔥", layout="wide")
st.title("Golden Section Search Interactive")

# -------------------------
# Sidebar للإدخالات
# -------------------------
st.sidebar.header("Inputs")
func_input = st.sidebar.text_input("Enter function of x (use np. functions):", "4*np.sin(x)*(1+np.cos(x))")
xl = st.sidebar.number_input("Lower bound xl:", value=0.0)
xu = st.sidebar.number_input("Upper bound xu:", value=5.0)
e = st.sidebar.number_input("Tolerance e:", value=0.01)
pause_time = st.sidebar.slider("Animation pause (seconds):", 0.0, 2.0, 0.5)
search_type = st.sidebar.selectbox("Search for:", ["Minimum", "Maximum"])
show_plot = st.sidebar.checkbox("Show plot for each iteration", value=True)

r = 0.618

# -------------------------
# تعريف الدالة
# -------------------------
def f(x):
    try:
        return eval(func_input, {"np": np, "x": x})
    except Exception as ex:
        st.error(f"Error evaluating function: {ex}")
        return np.nan

# -------------------------
# زر بدء البحث
# -------------------------
if st.button("Start Golden Section Search"):
    iter_num = 0
    history = []  # لتخزين كل iteration

    while (xu - xl)/2 > e:
        d = r * (xu - xl)
        x1 = xl + d
        x2 = xu - d

        fx1 = f(x1)
        fx2 = f(x2)

        # حفظ القيم
        history.append([iter_num+1, xl, xu, x1, fx1, x2, fx2])

        # عرض جدول لكل iteration
        df = pd.DataFrame(history, columns=["Iteration","xl","xu","x1","f(x1)","x2","f(x2)"])
        st.table(df)

        # رسم الدالة والنقاط
        if show_plot:
            x_vals = np.linspace(xl - 1, xu + 1, 400)
            y_vals = f(x_vals)
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines', name='f(x)'))
            fig.add_trace(go.Scatter(x=[x1], y=[fx1], mode='markers', marker=dict(color='red', size=10), name='x1'))
            fig.add_trace(go.Scatter(x=[x2], y=[fx2], mode='markers', marker=dict(color='green', size=10), name='x2'))
            fig.add_vline(x=xl, line_dash="dash", line_color="blue", annotation_text="xl")
            fig.add_vline(x=xu, line_dash="dash", line_color="orange", annotation_text="xu")
            st.plotly_chart(fig, use_container_width=True)
            time.sleep(pause_time)

        # تحديث المجال
        if search_type == "Maximum":
            if fx1 > fx2:
                xl = x2
            else:
                xu = x1
        else:  # Minimum
            if fx1 > fx2:
                xu = x1
            else:
                xl = x2

        iter_num += 1

    # النتيجة النهائية
    optimal_x = (xl + xu)/2
    st.success(f"✅ Finished! Approximate optimal x: {optimal_x:.5f} after {iter_num} iterations")
    st.info(f"Function value at optimal x: {f(optimal_x):.5f}")

    # حفظ النتائج كـ CSV
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(label="Download Iteration Data as CSV", data=csv, file_name='golden_section_iterations.csv', mime='text/csv')