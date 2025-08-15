
import streamlit as st
import pandas as pd
import numpy as np
import pickle

# --- Load Model Artifacts ---
@st.cache_resource
def load_artifacts():
    try:
        with open('app_artifacts.pkl', 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        return None

artifacts = load_artifacts()
if artifacts:
    kmeans_model = artifacts['kmeans_model']
    scaler = artifacts['scaler']
    cluster_names = artifacts['cluster_names']
    item_similarity_df = artifacts['item_similarity_df']
    products_list = artifacts['products_list']
    model_loaded = True
else:
    model_loaded = False

# --- Functions ---
def get_recommendations(product_name, similarity_matrix, num_recs=5):
    if product_name not in similarity_matrix:
        return ["Product not found."]
    sim_scores = similarity_matrix[product_name]
    sorted_scores = sim_scores.sort_values(ascending=False)
    top_products = sorted_scores.iloc[1:num_recs+1].index.tolist()
    return top_products

def predict_segment(recency, frequency, monetary):
    input_data = pd.DataFrame({'Recency': [recency], 'Frequency': [frequency], 'Monetary': [monetary]})
    input_log = np.log1p(input_data)
    input_scaled = scaler.transform(input_log)
    prediction = kmeans_model.predict(input_scaled)
    return cluster_names[prediction[0]]

# --- Streamlit App UI ---
st.set_page_config(page_title="Retail Analytics Dashboard", layout="wide")

# Initialize session_state
if 'recommendations' not in st.session_state:
    st.session_state.recommendations = None
if 'segment' not in st.session_state:
    st.session_state.segment = None

# Custom CSS
# Custom CSS for styling
# Custom CSS for styling
st.markdown(r'''
<style>
    /* Main background and default text color */
    .stApp {
        background-color: #0E1117; /* Dark charcoal background */
        color: #FAFAFA; /* Light text for the whole app */
    }

    /* Headers color */
    h1, h2, h3 {
        color: #58A6FF; /* A bright, readable blue */
    }

    /* Button styling */
    .stButton>button {
        background-color: #238636; /* Green button */
        color: white;
        font-weight: bold;
        border-radius: 12px;
        border: 1px solid #238636;
    }
    .stButton>button:hover {
        background-color: #2EA043; /* A slightly lighter green on hover */
        border: 1px solid #2EA043;
    }

    /* --- ADD THE NEW CODE HERE --- */
    /* Dropdown (Selectbox) styling */
    div[data-baseweb="select"] > div {
        background-color: #30363D; /* A lighter dark grey background */
        color: #FAFAFA; /* Bright white text */
    }
    /* ------------------------------ */

    /* Result card styling */
    .recommendation-card, .cluster-result {
        background-color: #161B22; /* Darker card background */
        color: #E0E7FF; /* Soft light text on cards */
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        border: 1px solid #30363D; /* Subtle border */
    }

    /* ... rest of your CSS ... */
</style>
''', unsafe_allow_html=True)

st.title('📈 Retail Analytics Dashboard')

if not model_loaded:
    st.error("Model file 'app_artifacts.pkl' not found. Please run the main script to generate it.")
else:
    col1, col2 = st.columns(2)

    # --- Column 1: Product Recommendation Module ---
    with col1:
        st.header("🎁 Product Recommender")
        selected_product = st.selectbox(
            'Select a product to get recommendations:',
            options=products_list,
            index=products_list.index('WHITE HANGING HEART T-LIGHT HOLDER')
        )
        if st.button('Get Recommendations'):
            st.session_state.recommendations = get_recommendations(selected_product, item_similarity_df)

        # FIX: Always have a container to prevent blank screen
        rec_placeholder = st.container()
        with rec_placeholder:
            if st.session_state.recommendations:
                st.subheader('Top 5 Similar Products:')
                for i, product in enumerate(st.session_state.recommendations):
                    st.markdown(f'<div class="recommendation-card"><b>{i+1}.</b> {product}</div>', unsafe_allow_html=True)
            else:
                st.info("Select a product and click the button to see recommendations.")


    # --- Column 2: Customer Segmentation Module ---
    with col2:
        st.header("👥 Customer Segment Predictor")
        recency = st.number_input('Recency (days since last purchase)', min_value=1, value=50)
        frequency = st.number_input('Frequency (total number of purchases)', min_value=1, value=5)
        monetary = st.number_input('Monetary (total spend in £)', min_value=1, value=500)
        
        if st.button('Predict Segment'):
            st.session_state.segment = predict_segment(recency, frequency, monetary)
        
        # FIX: Always have a container to prevent blank screen
        seg_placeholder = st.container()
        with seg_placeholder:
            if st.session_state.segment:
                st.markdown(f'<div class="cluster-result">Predicted Segment: {st.session_state.segment}</div>', unsafe_allow_html=True)
            else:
                st.info("Enter RFM values and click the button to predict the customer segment.")
