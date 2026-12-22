
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Import feature engineering function before loading model
from features import add_features

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏡",
    layout="wide"
)

# Load trained model
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.joblib"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    artifacts = load_model()
except Exception as e:
    st.error(f"Model loading error: {e}")
    st.stop()

# Dashboard header
st.title("🏡 House Price Prediction")
st.subheader("Machine Learning Based House Price Estimation")

st.write(
    "Predict the estimated selling price of a house "
    "using its property features and a trained Machine Learning model."
)

st.divider()

# Sidebar
st.sidebar.title("About Project")
st.sidebar.write(
    "This application uses a Gradient Boosting Regressor "
    "with an integrated preprocessing pipeline."
)

st.sidebar.info(
    "Developed using Python, Pandas, Scikit-learn and Streamlit."
)

# Dashboard overview
col1, col2, col3 = st.columns(3)

col1.metric("ML Algorithm", "Gradient Boosting")
col2.metric("Task", "Regression")
col3.metric("Prediction", "House Price")

st.divider()

st.header("🏠 Enter House Details")

st.write("Fill in the property details below to estimate its selling price.")

with st.form("house_prediction_form"):

    st.subheader("Property Information")

    c1, c2, c3 = st.columns(3)

    with c1:
        lot_area = st.number_input(
            "Lot Area",
            min_value=1,
            value=8450
        )

        overall_qual = st.slider(
            "Overall Quality",
            1, 10, 7
        )

        overall_cond = st.slider(
            "Overall Condition",
            1, 10, 5
        )

        year_built = st.number_input(
            "Year Built",
            min_value=1800,
            max_value=2026,
            value=2003
        )

        year_remod = st.number_input(
            "Year Remodeled",
            min_value=1800,
            max_value=2026,
            value=2003
        )

    with c2:
        living_area = st.number_input(
            "Living Area (GrLivArea)",
            min_value=1,
            value=1710
        )

        basement_area = st.number_input(
            "Basement Area",
            min_value=0,
            value=856
        )

        bedrooms = st.number_input(
            "Bedrooms",
            min_value=0,
            value=3
        )

        full_bath = st.number_input(
            "Full Bathrooms",
            min_value=0,
            value=2
        )

        half_bath = st.number_input(
            "Half Bathrooms",
            min_value=0,
            value=1
        )

    with c3:
        basement_full = st.number_input(
            "Basement Full Bathrooms",
            min_value=0,
            value=1
        )

        basement_half = st.number_input(
            "Basement Half Bathrooms",
            min_value=0,
            value=0
        )

        garage_cars = st.number_input(
            "Garage Capacity",
            min_value=0,
            value=2
        )

        year_sold = st.number_input(
            "Year Sold",
            min_value=1800,
            max_value=2026,
            value=2008
        )

    st.divider()

    st.subheader("Categorical Information")

    c4, c5, c6 = st.columns(3)

    with c4:
        neighborhood = st.text_input(
            "Neighborhood",
            value="NAmes"
        )

    with c5:
        house_style = st.text_input(
            "House Style",
            value="2Story"
        )

    with c6:
        kitchen_quality = st.text_input(
            "Kitchen Quality",
            value="Gd"
        )

    st.caption(
        "Enter category values matching the dataset, "
        "including their spelling and capitalization."
    )

    predict_button = st.form_submit_button(
        "🔍 Predict House Price",
        use_container_width=True
    )

# Prediction
if predict_button:

    if year_built > year_sold:
        st.error("Year Built cannot be later than Year Sold.")

    elif year_remod > year_sold:
        st.error("Year Remodeled cannot be later than Year Sold.")

    elif not neighborhood.strip() or not house_style.strip() or not kitchen_quality.strip():
        st.error("Please enter all categorical property details.")

    else:
        input_data = pd.DataFrame([{
            "LotArea": lot_area,
            "OverallQual": overall_qual,
            "OverallCond": overall_cond,
            "YearBuilt": year_built,
            "YearRemodAdd": year_remod,
            "GrLivArea": living_area,
            "TotalBsmtSF": basement_area,
            "BedroomAbvGr": bedrooms,
            "FullBath": full_bath,
            "HalfBath": half_bath,
            "BsmtFullBath": basement_full,
            "BsmtHalfBath": basement_half,
            "GarageCars": garage_cars,
            "YrSold": year_sold,
            "Neighborhood": neighborhood.strip(),
            "HouseStyle": house_style.strip(),
            "KitchenQual": kitchen_quality.strip()
        }])

        try:
            prediction = artifacts.predict(input_data)[0]

            st.divider()
            st.success("House Price Prediction Successful!")

            st.subheader("🏡 Estimated House Price")

            st.metric(
                label="Predicted Selling Price",
                value=f"${prediction:,.2f}"
            )

            st.info(
                "This is an estimated price generated by the "
                "trained Machine Learning model, not a guaranteed market value."
            )

            with st.expander("View Submitted House Details"):
                st.dataframe(input_data, use_container_width=True)

        except Exception as e:
            st.error(f"Prediction Error: {e}")

st.divider()

st.caption(
    "House Price Prediction | Machine Learning Regression Project"
)
