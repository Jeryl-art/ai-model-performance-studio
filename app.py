
import streamlit as st
import numpy as np
import time
import platform
import pandas as pd

st.set_page_config(
    page_title="AI Model Performance Studio",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ AI Model Performance Studio")

st.write(
    "A laboratory for measuring computing "
    "performance and exploring AI inference."
)

st.divider()

# System information
st.subheader("System Information")

col1, col2 = st.columns(2)

col1.metric("Operating System", platform.system())
col2.metric("Processor Architecture", platform.machine())

st.divider()

# Store experiment results
if "results" not in st.session_state:
    st.session_state.results = []

# Performance experiment
st.subheader("Computing Performance Experiment")

size = st.slider(
    "Choose the matrix size",
    100, 1500, 500, 100
)

if st.button("Run Performance Test"):

    matrix_a = np.random.rand(size, size)
    matrix_b = np.random.rand(size, size)

    start = time.perf_counter()
    result = matrix_a @ matrix_b
    end = time.perf_counter()

    elapsed = end - start

    st.session_state.results.append({
        "Matrix Size": size,
        "Processing Time (seconds)": round(elapsed, 6)
    })

    st.success("Experiment completed!")

    col1, col2 = st.columns(2)

    col1.metric("Processing Time", f"{elapsed:.6f} seconds")
    col2.metric("Matrix Size", f"{size} × {size}")

    st.write("Result matrix shape:", result.shape)

st.divider()

# Display experiment history
st.subheader("Experiment History")

if st.session_state.results:

    df = pd.DataFrame(st.session_state.results)

    st.dataframe(df, use_container_width=True)

    st.subheader("Performance Comparison")

    chart_data = df.set_index("Matrix Size")[
        "Processing Time (seconds)"
    ]

    st.bar_chart(chart_data)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Experiment Results",
        data=csv,
        file_name="ai_performance_results.csv",
        mime="text/csv"
    )

    if st.button("Clear Experiment History"):
        st.session_state.results = []
        st.rerun()

else:
    st.info("Run your first experiment to see results here.")

st.divider()

st.caption(
    "AI Model Performance Studio | Version 2.0"
)
