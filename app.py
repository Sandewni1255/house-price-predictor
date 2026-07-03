import streamlit as st
import pandas as pd
import pickle
import plotly.express as px
import re

# Set up the premium page config
st.set_page_config(
    page_title="Syrenn Analytics | Valuation Engine",
    layout="wide"
)

#  modern UX styling
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    h1 { color: #00ffcc !important; font-family: 'Helvetica Neue', sans-serif; font-weight: 800; margin-bottom: 0px; }
    .price-box {
        background-color: #16221f;
        border: 2px solid #00ffcc;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        margin-bottom: 25px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("Syrenn Analytics")
st.subheader("Enterprise Real Estate Engine")
st.markdown("---")

# Initialize session state tracking
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

# Logout action button logic
if st.session_state.logged_in:
    col_space, col_btn = st.columns([9, 1])
    with col_btn:
        if st.button(" Log Out", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.rerun()

# DYNAMIC INTERFACE ROUTING 
if not st.session_state.logged_in:
    #  the login panel 
    left_space, center_col, right_space = st.columns([1, 1.5, 1])
    
    with center_col:
        tab1, tab2 = st.tabs([" Sign In", " Create Account"])
        
        with tab1:
            st.markdown("### Client Login")
            user_input = st.text_input("Username or Email", key="login_user")
            pass_input = st.text_input("Password", type="password", key="login_pass")
            
            if st.button("Sign In", use_container_width=True):
                if user_input and pass_input:
                    st.session_state.logged_in = True
                    st.session_state.username = user_input
                    st.success("Access Granted! Loading Engine...")
                    st.rerun()
                else:
                    st.error("Please enter both username and password.")
            
        with tab2:
            st.markdown("### Create Your Account")
            new_user = st.text_input("Choose a Username", key="signup_user")
            new_email = st.text_input("Email Address", key="signup_email")
            
            # Birthday (Date Selector) & Phone Number (10 digits)
            birthday = st.date_input("Select Birthday", min_value=pd.to_datetime("1920-01-01"), max_value=pd.to_datetime("today"))
            phone = st.text_input("Phone Number (10 digits)", max_chars=10, help="Enter your 10-digit mobile number")
            
            new_pass = st.text_input("Choose a Password", type="password", key="signup_pass")
            confirm_pass = st.text_input("Confirm Password", type="password")
            
            if st.button("Register & Launch Engine", use_container_width=True):
                clean_phone = re.sub(r'\D', '', phone)  # Strip out non-digits
                
                if new_pass != confirm_pass:
                    st.error("Passwords do not match!")
                elif len(clean_phone) != 10:
                    st.error(" Invalid Phone Number! Your phone number must be exactly 10 digits.")
                elif not new_user or not new_pass or not new_email:
                    st.error("Please fill out all required authentication fields.")
                else:
                    # INSTANT REDIRECT TO HOME PAGE
                    st.session_state.logged_in = True
                    st.session_state.username = new_user
                    st.success("Account created successfully! Logging you in instantly...")
                    st.rerun()

else:
    # --- HOMEPAGE REAL ESTATE SYSTEM ---
    st.info(f"Connected Session: Active User ({st.session_state.username})")
    
    # Load our model brain
    with open('house_model.pkl', 'rb') as f:
        model = pickle.load(f)

    feature_names = ['Bedrooms', 'Bathrooms', 'Living Sqft', 'Lot Sqft', 'Floors', 'Waterfront', 'View', 'Condition', 'Grade', 'Year Built']

    col1, col2 = st.columns([1.1, 1], gap="large")

    with col1:
        st.markdown("### Property Specifications")
        
        r1_c1, r1_c2, r1_c3 = st.columns(3)
        with r1_c1:
            sqft_living = st.number_input("Living Space (Sqft)", min_value=300, max_value=10000, value=1800, step=50)
        with r1_c2:
            bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10, value=3, step=1)
        with r1_c3:
            bathrooms = st.number_input("Bathrooms", min_value=0.5, max_value=6.0, value=2.0, step=0.25)

        r2_c1, r2_c2, r2_c3 = st.columns(3)
        with r2_c1:
            grade = st.number_input("Construction Grade (1-13)", min_value=1, max_value=13, value=7, step=1)
        with r2_c2:
            yr_built = st.number_input("Year Built", min_value=1900, max_value=2026, value=1975, step=1)
        with r2_c3:
            floors = st.number_input("Floors", min_value=1.0, max_value=3.5, value=1.0, step=0.5)

        r3_c1, r3_c2, r3_c3 = st.columns(3)
        with r3_c1:
            view = st.number_input("View Quality (0-4)", min_value=0, max_value=4, value=0, step=1)
        with r3_c2:
            condition = st.number_input("Overall Condition (1-5)", min_value=1, max_value=5, value=3, step=1)
        with r3_c3:
            sqft_lot = st.number_input("Total Lot Size (Sqft)", min_value=500, max_value=100000, value=5000, step=500)
            
        waterfront_choice = st.radio("Waterfront Property?", ["No", "Yes"], horizontal=True)
        waterfront = 1 if waterfront_choice == "Yes" else 0

    # INSTANT PREDICTION 
    input_data = pd.DataFrame([[bedrooms, bathrooms, sqft_living, sqft_lot, floors, waterfront, view, condition, grade, yr_built]], 
                              columns=['bedrooms', 'bathrooms', 'sqft_living', 'sqft_lot', 'floors', 'waterfront', 'view', 'condition', 'grade', 'yr_built'])

    prediction = model.predict(input_data)[0]

    with col2:
        st.markdown("###  Live Valuation Engine")
        
        st.markdown(f"""
            <div class="price-box">
                <span style="color: #aaaaaa; font-size: 14px; text-transform: uppercase; letter-spacing: 2px;">Estimated Market Value</span>
                <h2 style="color: #00ffcc; font-size: 42px; margin-top: 5px; margin-bottom: 0px;">${prediction:,.2f}</h2>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### AI Feature Breakdown")
        
        importances = model.feature_importances_
        importance_df = pd.DataFrame({
            'Feature': feature_names,
            'Importance Score': importances
        }).sort_values(by='Importance Score', ascending=True)
        
        fig = px.bar(
            importance_df, 
            x='Importance Score', 
            y='Feature', 
            orientation='h',
            color='Importance Score',
            color_continuous_scale=['#005544', '#00ffcc']
        )
        
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#ffffff',
            xaxis=dict(showgrid=False, title="Relative Model Impact"),
            yaxis=dict(title=None),
            coloraxis_showscale=False,
            height=320,
            margin=dict(l=0, r=0, t=10, b=10)
        )
        
        st.plotly_chart(fig, use_container_width=True)