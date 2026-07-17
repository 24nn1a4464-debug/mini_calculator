import streamlit as st

# Title
st.title("🧮 Simple Calculator 🧮")

# User Inputs
num1 = st.number_input("Enter First Number", value=0.0)
num2 = st.number_input("Enter Second Number", value=0.0)

# Operation Selection
operation = st.selectbox(
    "Choose Operation",
    ["+", "-", "×", "÷"]
)

# Calculate Button
if st.button("Calculate"):

    if operation == "+":
        result = num1 + num2
        st.success(f"Result: {result}")

    elif operation == "-":
        result = num1 - num2
        st.success(f"Result: {result}")

    elif operation == "×":
        result = num1 * num2
        st.success(f"Result: {result}")

    elif operation == "÷":
        if num2 != 0:
            result = num1 / num2
            st.success(f"Result: {result}")
        else:
            st.error("❌ Division by zero is not allowed!")

# Footer
st.write("---")
st.write("Created with Streamlit")