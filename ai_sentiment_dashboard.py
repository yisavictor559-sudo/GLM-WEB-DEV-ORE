import streamlit as st
from transformers import pipeline

# 1. Setup the page
st.set_page_config(page_title="AI Sentiment Dashboard", page_icon="🧠")
st.title("🧠 Real AI Sentiment Analyzer")
st.write("Type any text below, and the local Transformer AI will analyze the emotion behind it.")

# 2. Load the AI Model (using st.cache_resource so it only loads once!)
@st.cache_resource
def load_model():
    # This loads the Hugging Face model locally
    return pipeline("sentiment-analysis")

with st.spinner("Loading AI Model into memory (this takes a few seconds)..."):
    sentiment_pipeline = load_model()

# 3. The User Interface
user_text = st.text_area("Enter text to analyze:", "I absolutely love learning about Cloud AI, it is amazing!")

if st.button("Analyze Sentiment 🚀"):
    if user_text.strip() == "":
        st.warning("Please enter some text first!")
    else:
        with st.spinner("AI is thinking..."):
            # Run the actual AI model
            result = sentiment_pipeline(user_text)[0]
            
            label = result['label']
            score = round(result['score'] * 100, 2)
            
            # Display the results beautifully
            st.success("Analysis Complete!")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Detected Emotion", value=label)
            with col2:
                st.metric(label="Confidence Score", value=f"{score}%")
                
            if label == "POSITIVE":
                st.balloons() # A fun celebration for positive text!