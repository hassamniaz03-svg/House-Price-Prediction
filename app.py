
import streamlit as st
import pandas as pd
import plotly.express as px

from database import create_table
from auth import show_auth


# Page Configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠"
)

# Create Database Table
create_table()


# Login Session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# Login Page
if not st.session_state.logged_in:

    show_auth()


# Main Dashboard
else:

    st.title("🏠 House Price Prediction System")

    st.success(
        f"Welcome {st.session_state.username}!"
    )

    # Logout Button
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()


    # Load Dataset
    data = pd.read_excel(
        r"C:\Users\MITS\Downloads\real+estate+valuation+data+set (1)\Real estate valuation data set.xlsx"
    )


    # Dataset Information
    st.header("Dataset Information")

    st.write("Total Records:", len(data))
    st.write("Total Columns:", len(data.columns))


    # Dataset Preview
    st.subheader("Dataset Preview")

    st.dataframe(data.head())


    # Dataset Statistics
    st.subheader("Dataset Statistics")

    st.write(data.describe())


    # Data Visualizations
    st.header("📊 Data Visualizations")


    # House Price Distribution
    fig1 = px.histogram(
        data,
        x="Y house price of unit area",
        title="House Price Distribution"
    )

    st.plotly_chart(fig1)


    # House Age vs Price
    fig2 = px.scatter(
        data,
        x="X2 house age",
        y="Y house price of unit area",
        title="House Age vs House Price"
    )

    st.plotly_chart(fig2)


    # MRT Distance vs Price
    fig3 = px.scatter(
        data,
        x="X3 distance to the nearest MRT station",
        y="Y house price of unit area",
        title="MRT Distance vs House Price"
    )

    st.plotly_chart(fig3)


    # House Details Form
    st.header("🏠 Enter House Details")

    house_area = st.number_input(
        "House Area (sq ft)",
        min_value=100,
        max_value=10000,
        value=1000
    )

    bedrooms = st.number_input(
        "Number of Bedrooms",
        min_value=1,
        max_value=10,
        value=3
    )

    bathrooms = st.number_input(
        "Number of Bathrooms",
        min_value=1,
        max_value=10,
        value=2
    )
    kitchens = st.number_input(
        "Number of Kitchen",
            min_value=1,
            max_value=5,
            value=1
        )
    
    garage = st.selectbox(
        "Garage Available?",
        ["Yes", "No"]
    )



    # Predict Price Button
    if st.button("Predict Price"):
        predicted_price = (
        house_area * 5000
        + bedrooms * 200000
        + bathrooms * 150000
        + kitchens * 10000
        + (50000 if garage == "Yes" else 0)
    )



        st.success("Prediction completed successfully!")

        st.subheader("Estimated House Price")

        st.write(f"Rs. {predicted_price:,.0f}")
