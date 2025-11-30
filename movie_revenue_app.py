import streamlit as st
import joblib
import numpy as np
import os
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Movie Revenue Predictor",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .prediction-box {
        background-color: #f0f2f6;
        padding: 2rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin-top: 2rem;
    }
    .metric-card {
        background-color: white;
        padding: 1rem;
        border-radius: 5px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    """Load the trained model with caching"""
    try:
        model_path = "movie_revenue_model.pkl"
        if not os.path.exists(model_path):
            st.error(f"❌ Model file '{model_path}' not found!")
            st.stop()
        return joblib.load(model_path)
    except Exception as e:
        st.error(f"❌ Error loading model: {str(e)}")
        st.stop()

# Load model
model = load_model()

# Header
st.markdown('<p class="main-header">🎬 Movie Revenue Prediction</p>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar with information
with st.sidebar:
    st.header("ℹ️ About")
    st.write("""
    This app predicts movie revenue based on various features:
    - Budget, Popularity, Runtime
    - Release timing and age
    - ROI, Genres, and Keywords
    """)
    st.markdown("---")
    st.header("📊 Instructions")
    st.write("""
    1. Fill in all the movie details
    2. Click 'Predict Revenue' button
    3. View the predicted revenue
    """)
    st.markdown("---")
    st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d')}")

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Movie Details")
    
    budget = st.number_input(
        "💰 Budget (USD)",
        min_value=0,
        value=50000000,
        step=1000000,
        help="Total production budget of the movie"
    )
    
    popularity = st.number_input(
        "⭐ Popularity Score",
        min_value=0.0,
        value=50.0,
        step=0.1,
        help="Popularity score based on various metrics"
    )
    
    runtime = st.number_input(
        "⏱️ Runtime (minutes)",
        min_value=0,
        value=120,
        step=5,
        help="Duration of the movie in minutes"
    )
    
    release_month = st.number_input(
        "📅 Release Month",
        min_value=1,
        max_value=12,
        value=6,
        help="Month when the movie was/will be released (1-12)"
    )

with col2:
    st.subheader("📈 Additional Features")
    
    movie_age = st.number_input(
        "🎂 Movie Age",
        min_value=0,
        value=0,
        step=1,
        help="Age of the movie (2024 - release year)"
    )
    
    roi = st.number_input(
        "📊 ROI (Return on Investment)",
        min_value=0.0,
        value=2.0,
        step=0.1,
        help="ROI = (revenue - budget) / budget"
    )
    
    num_genres = st.number_input(
        "🎭 Number of Genres",
        min_value=0,
        max_value=10,
        value=2,
        step=1,
        help="Total number of genres associated with the movie"
    )
    
    words = st.number_input(
        "🔑 Number of Keywords",
        min_value=0,
        value=10,
        step=1,
        help="Total number of keywords/tags for the movie"
    )

st.markdown("---")

# Display input summary
with st.expander("📋 Review Your Inputs", expanded=False):
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Budget", f"${budget:,.0f}")
    with col2:
        st.metric("Popularity", f"{popularity:.1f}")
    with col3:
        st.metric("Runtime", f"{runtime} min")
    with col4:
        st.metric("Release Month", f"{release_month}")

# Prediction section
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    predict_button = st.button(
        "🚀 Predict Revenue",
        use_container_width=True,
        type="primary"
    )

if predict_button:
    # Validate inputs
    if budget == 0:
        st.warning("⚠️ Budget cannot be zero for accurate prediction.")
    elif runtime == 0:
        st.warning("⚠️ Runtime cannot be zero.")
    else:
        try:
            # Prepare features (order must match training data)
            features = np.array([[
                budget, popularity, runtime, release_month,
                movie_age, roi, words, num_genres
            ]])
            
            # Make prediction
            with st.spinner("🔮 Predicting revenue..."):
                prediction = model.predict(features)
                predicted_revenue = prediction[0]
            
            # Display results
            st.markdown("---")
            st.markdown('<div class="prediction-box">', unsafe_allow_html=True)
            
            st.markdown("### 🎯 Prediction Result")
            
            # Main prediction display
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.markdown(f"<h1 style='text-align: center; color: #1f77b4;'>{predicted_revenue:,.0f}</h1>", unsafe_allow_html=True)
                st.markdown(f"<p style='text-align: center; font-size: 1.2rem;'>USD</p>", unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Additional metrics
            col1, col2, col3 = st.columns(3)
            
            with col1:
                profit = predicted_revenue - budget
                st.metric(
                    "💰 Estimated Profit",
                    f"${profit:,.0f}",
                    delta=f"{((profit/budget)*100):.1f}%" if budget > 0 else "N/A"
                )
            
            with col2:
                calculated_roi = (predicted_revenue - budget) / budget if budget > 0 else 0
                st.metric(
                    "📈 Calculated ROI",
                    f"{calculated_roi:.2f}x",
                    delta=f"{((calculated_roi - roi) * 100):.1f}%" if roi > 0 else None
                )
            
            with col3:
                efficiency = predicted_revenue / budget if budget > 0 else 0
                st.metric(
                    "⚡ Revenue Efficiency",
                    f"{efficiency:.2f}x",
                    help="Revenue per dollar of budget"
                )
            
            # Success message
            st.success("✅ Prediction completed successfully!")
            
        except Exception as e:
            st.error(f"❌ Error making prediction: {str(e)}")
            st.info("Please check your inputs and try again.")

# Footer
st.markdown("---")
st.caption("💡 Tip: For more accurate predictions, ensure all values are realistic and based on historical data.")
