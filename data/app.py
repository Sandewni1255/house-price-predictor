import streamlit as st
import pandas as pd
import pickle
import numpy as np

# 1. Initialize Page and Theme Configurations
st.set_page_config(
    page_title="Syrenn Analytics | Enterprise Property Valuations",
    page_icon="🔮",
    layout="wide"
)

# Load the trained ML brain safely
with open('house_model.pkl', 'rb') as f:
    model = pickle.load(f)

# 2. Injecting Premium Custom CSS (Deep Blue, Slate Dark, and Emerald Accents)
st.markdown("""
    <style>
    /* Global Background and Typography Overrides */
    .stApp {
        background-color: #0F172A; /* Premium Slate Gray Dark Mode */
    }
    
    /* Hero Banner Configuration */
    .hero-banner {
        background: linear-gradient(135deg, #1E3A8A 0%, #0F172A 100%); /* Deep Blue Corporate Trust Gradient */
        padding: 3rem 2.5rem;
        border-radius: 16px;
        border: 1px solid #1E40AF;
        margin-bottom: 2.5rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    }
    .hero-banner h1 { margin: 0; font-weight: 800; font-size: 2.8rem; color: #FFFFFF; }
    .hero-banner p { margin: 8px 0 0 0; color: #94A3B8; font-size: 1.2rem; }
    
    /* Structural Card Containers */
    .ui-card {
        background-color: #1E293B; /* Slightly lighter slate for contrast */
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        height: 100%;
    }
    
    /* Section Labels */
    .card-header {
        color: #38BDF8; /* Radiant Cyan */
        font-size: 1.2rem;
        font-weight: 700;
        margin-bottom: 1.2rem;
        border-bottom: 2px solid #334155;
        padding-bottom: 6px;
    }
    </style>
""", unsafe_with_html=True)

# 3. Enterprise Hero Banner Front-End Element
st.markdown("""
    <div class="hero-banner">
        <h1>Syrenn Analytics</h1>
        <p>AI-Powered Predictive Property Valuation Engine & Geographic Diagnostics</p>
    </div>
""", unsafe_with_html=True)

# 4. Global Structural Input Grid Framework split into 3 pillars
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="ui-card">', unsafe_with_html=True)
    st.markdown('<div class="card-header">📐 Card 1: Core Attributes</div>', unsafe_with_html=True)
    sqft_living = st.number_input("Living Area (Sqft)", min_value=300, max_value=15000, value=1800, step=50)
    sqft_lot = st.number_input("Total Lot Size (Sqft)", min_value=500, max_value=500000, value=5000, step=100)
    floors = st.slider("Number of Floors", min_value=1.0, max_value=4.0, value=1.5, step=0.5)
    st.markdown('</div>', unsafe_with_html=True)

with col2:
    st.markdown('<div class="ui-card">', unsafe_with_html=True)
    st.markdown('<div class="card-header">Card 2: Rooms & Design</div>', unsafe_with_html=True)
    bedrooms = st.slider("Bedrooms / BHK", min_value=1, max_value=10, value=3)
    bathrooms = st.slider("Bathrooms", min_value=1.0, max_value=8.0, value=2.25, step=0.25)
    yr_built = st.slider("Year Built Profile", min_value=1900, max_value=2026, value=1985)
    st.markdown('</div>', unsafe_with_html=True)

with col3:
    st.markdown('<div class="ui-card">', unsafe_with_html=True)
    st.markdown('<div class="card-header">💎 Card 3: Premium Specs</div>', unsafe_with_html=True)
    waterfront = st.segmented_control("Waterfront Premium Location", options=[0, 1], format_func=lambda x: "Yes" if x == 1 else "No", default=0)
    view = st.feedback("stars") if hasattr(st, "feedback") else st.slider("View Quality Score", 0, 4, 1)
    view_clean = view if isinstance(view, int) else (view if view is not None else 1)
    condition = st.slider("Interior Condition Scale (1-5)", 1, 5, 3)
    grade = st.slider("Construction Quality Grade (1-13)", 1, 13, 7)
    st.markdown('</div>', unsafe_with_html=True)

st.markdown("<br>", unsafe_with_html=True)

# 5. Interactive Valuation Calculation Block
calculate_btn = st.button("Run Syrenn Valuation Engine", type="primary", use_container_width=True)

if calculate_btn:
    # Package parameters safely for processing
    input_data = pd.DataFrame([[
        bedrooms, bathrooms, sqft_living, sqft_lot, 
        floors, waterfront, view_clean, condition, grade, yr_built
    ]], columns=['bedrooms', 'bathrooms', 'sqft_living', 'sqft_lot', 'floors', 'waterfront', 'view', 'condition', 'grade', 'yr_built'])
    
    valuation = model.predict(input_data)[0]
    
    if valuation < 0:
        st.error("⚠️ Selected characteristic specifications yield an unrealistic valuation profile. Readjust parameters.")
    else:
        st.balloons()
        # Emerald Green (#10B981) Accent styling for the final valuation window
        st.markdown(f"""
            <div style="background: linear-gradient(135deg, #059669 0%, #10B981 100%); padding: 2.5rem; border-radius: 12px; text-align: center; color: white; box-shadow: 0 10px 25px rgba(16,185,129,0.3); margin-bottom: 2rem;">
                <span style="text-transform: uppercase; letter-spacing: 2px; font-size: 0.95rem; font-weight: 600; opacity: 0.9;">Syrenn Verified Market Value Estimate</span>
                <h1 style="margin: 5px 0 0 0; font-size: 3.8rem; font-weight: 800; color: white;">${valuation:,.2f}</h1>
            </div>
        """, unsafe_with_html=True)

# 6. Data Decoration Visualization Section (Interactive Regional Map)
st.markdown("### 🗺️ King County Property Density & Location Map")
st.write("Below is the structural density distribution of real estate listings recorded across King County.")

# Loading the real geographical coordinates directly from your saved csv file
@st.cache_data
def get_map_data():
    geo_df = pd.read_csv('kc_house_data.csv')
    return geo_df[['lat', 'long']].rename(columns={'lat': 'latitude', 'long': 'longitude'})

try:
    map_coordinates = get_map_data()
    st.map(map_coordinates, color="#00c6ff", size=15)
except Exception as e:
    st.info("Place your 'kc_house_data.csv' file in the directory to overlay geospatial coordinate matrices mapping here!")