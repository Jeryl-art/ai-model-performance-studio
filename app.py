
import streamlit as st
import numpy as np
import time
import platform

st.set_page_config(
    page_title="AI Model Performance Studio",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ AI Model Performance Studio")

st.write(
    "A simple laboratory for measuring computing "
    "performance and exploring AI inference."
)

st.divider()

st.subheader("System Information")

col1, col2 = st.columns(2)

with col1:
    st.metric("Operating System", platform.system())

with col2:
    st.metric("Processor Architecture", platform.machine())

st.divider()

st.subheader("Computing Performance Experiment")

size = st.slider(
    "Choose the matrix size",
    min_value=100,
    max_value=1500,
    value=500,
    step=100
)

if st.button("Run Performance Test"):
    matrix_a = np.random.rand(size, size)
    matrix_b = np.random.rand(size, size)

    start_time = time.perf_counter()

    result = matrix_a @ matrix_b

    end_time = time.perf_counter()

    elapsed = end_time - start_time

    st.success("Experiment completed!")

    col1, col2 = st.columns(2)

    col1.metric("Processing Time", f"{elapsed:.4f} seconds")
    col2.metric("Matrix Size", f"{size} × {size}")

    st.write("Result matrix shape:", result.shape)

st.divider()

st.caption(
    "AI Model Performance Studio | Version 1.0"
)
