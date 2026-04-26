import streamlit as st
import requests
import pandas as pd
from datetime import datetime

# Set page config
st.set_page_config(
    page_title="Spam Classifier",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .spam-badge {
        background-color: #ff6b6b;
        color: white;
        padding: 10px 20px;
        border-radius: 5px;
        font-weight: bold;
        display: inline-block;
    }
    .ham-badge {
        background-color: #51cf66;
        color: white;
        padding: 10px 20px;
        border-radius: 5px;
        font-weight: bold;
        display: inline-block;
    }
    .confidence-meter {
        background-color: #f0f0f0;
        border-radius: 10px;
        padding: 10px;
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# API Configuration
API_URL = "http://localhost:8000"

# Initialize session state
if 'history' not in st.session_state:
    st.session_state.history = []

# Title
st.title("📧 Spam Classifier")
st.markdown("Detect spam and legitimate emails using Machine Learning")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    api_url = st.text_input(
        "API URL",
        value=API_URL,
        help="Enter the FastAPI server URL"
    )
    
    st.markdown("---")
    st.header("📊 Statistics")
    if st.session_state.history:
        total = len(st.session_state.history)
        spam_count = sum(1 for item in st.session_state.history if item['prediction'] == 0)
        ham_count = total - spam_count
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total", total)
        with col2:
            st.metric("Spam", spam_count)
        with col3:
            st.metric("Ham", ham_count)
    else:
        st.info("No predictions made yet")
    
    st.markdown("---")
    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.success("History cleared!")

# Main content area
tab1, tab2, tab3 = st.tabs(["🔍 Single Prediction", "📤 Batch Upload", "📜 History"])

# Tab 1: Single Prediction
with tab1:
    st.subheader("Classify a Single Email")
    
    email_input = st.text_area(
        "Enter email message:",
        height=150,
        placeholder="Paste your email text here..."
    )
    
    col1, col2 = st.columns(2)
    with col1:
        classify_btn = st.button("🔍 Classify", use_container_width=True)
    with col2:
        clear_btn = st.button("🗑️ Clear", use_container_width=True)
    
    if clear_btn:
        email_input = ""
        st.rerun()
    
    if classify_btn and email_input.strip():
        try:
            # Show loading spinner
            with st.spinner("Analyzing email..."):
                response = requests.post(
                    f"{api_url}/predict",
                    json={"message": email_input},
                    timeout=10
                )
            
            if response.status_code == 200:
                result = response.json()
                
                # Store in history
                st.session_state.history.append({
                    'message': email_input[:50] + "..." if len(email_input) > 50 else email_input,
                    'prediction': result['prediction'],
                    'category': result['category'],
                    'confidence': result['confidence'],
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                
                # Display results
                st.markdown("---")
                st.subheader("📊 Classification Result")
                
                # Prediction badge
                if result['category'] == 'spam':
                    st.markdown(f"<div class='spam-badge'>⚠️ SPAM DETECTED</div>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<div class='ham-badge'>✅ LEGITIMATE</div>", unsafe_allow_html=True)
                
                # Confidence meter
                st.markdown("#### Confidence Score")
                confidence_pct = result['confidence'] * 100
                st.progress(result['confidence'])
                st.write(f"**{confidence_pct:.2f}%** confident this is **{result['category'].upper()}**")
                
                # Detailed info
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Category", result['category'].capitalize())
                with col2:
                    st.metric("Confidence", f"{confidence_pct:.2f}%")
                with col3:
                    st.metric("Prediction Code", result['prediction'])
                
                st.success("Classification complete!")
            else:
                st.error(f"API Error: {response.status_code}")
        
        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to API. Make sure the FastAPI server is running on http://localhost:8000")
        except Exception as e:
            st.error(f" Error: {str(e)}")
    elif classify_btn:
        st.warning("⚠️ Please enter an email message")

# Tab 2: Batch Upload
with tab2:
    st.subheader("Batch Email Classification")
    st.write("Upload a CSV file with emails to classify multiple messages at once")
    
    uploaded_file = st.file_uploader(
        "Choose CSV file",
        type="csv",
        help="CSV should have a 'message' or 'email' column"
    )
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.write(f"Loaded {len(df)} emails")
            
            # Detect message column
            message_col = None
            for col in ['message', 'email', 'text', 'body']:
                if col in df.columns:
                    message_col = col
                    break
            
            if message_col is None:
                st.error("No 'message', 'email', 'text', or 'body' column found")
            else:
                if st.button("Classify All", use_container_width=True):
                    try:
                        with st.spinner(f"Classifying {len(df)} emails..."):
                            messages = df[message_col].tolist()
                            response = requests.post(
                                f"{api_url}/predict-batch",
                                json=messages,
                                timeout=30
                            )
                        
                        if response.status_code == 200:
                            results = response.json()
                            
                            # Create results dataframe
                            results_df = pd.DataFrame({
                                'Original Message': [msg[:50] + "..." if len(msg) > 50 else msg for msg in messages],
                                'Category': [r['category'].upper() for r in results],
                                'Confidence': [f"{r['confidence']*100:.2f}%" for r in results],
                                'Prediction Code': [r['prediction'] for r in results]
                            })
                            
                            # Display results
                            st.dataframe(results_df, use_container_width=True)
                            
                            # Summary
                            spam_count = sum(1 for r in results if r['prediction'] == 0)
                            ham_count = len(results) - spam_count
                            
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.metric("Total", len(results))
                            with col2:
                                st.metric("Spam", spam_count)
                            with col3:
                                st.metric("Legitimate", ham_count)
                            
                            # Download results
                            csv = results_df.to_csv(index=False)
                            st.download_button(
                                label="📥 Download Results (CSV)",
                                data=csv,
                                file_name="classification_results.csv",
                                mime="text/csv",
                                use_container_width=True
                            )
                            
                            st.success("Batch classification complete!")
                        else:
                            st.error(f"API Error: {response.status_code}")
                    
                    except requests.exceptions.ConnectionError:
                        st.error("Cannot connect to API")
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
        
        except Exception as e:
            st.error(f"Error loading file: {str(e)}")

# Tab 3: History
with tab3:
    st.subheader("Classification History")
    
    if st.session_state.history:
        history_df = pd.DataFrame(st.session_state.history)
        
        # Display as table
        st.dataframe(
            history_df[['timestamp', 'message', 'category', 'confidence']].rename(columns={
                'timestamp': 'Time',
                'message': 'Message',
                'category': 'Category',
                'confidence': 'Confidence'
            }),
            use_container_width=True
        )
        
        # Stats
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Predictions", len(st.session_state.history))
        with col2:
            spam_pct = (sum(1 for h in st.session_state.history if h['prediction'] == 0) / len(st.session_state.history)) * 100
            st.metric("Spam %", f"{spam_pct:.1f}%")
        with col3:
            avg_confidence = sum(h['confidence'] for h in st.session_state.history) / len(st.session_state.history)
            st.metric("Avg Confidence", f"{avg_confidence*100:.2f}%")
    else:
        st.info("📭 No classification history yet. Start by classifying an email!")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: gray; font-size: 12px;'>
    <p>Spam Classifier v1.0 | Powered by FastAPI & Streamlit</p>
    </div>
    """, unsafe_allow_html=True)
