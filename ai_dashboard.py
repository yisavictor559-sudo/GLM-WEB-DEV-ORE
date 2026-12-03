import streamlit as st
import time

# 1. Setup the page
st.set_page_config(page_title="AI Data Dashboard", page_icon="🤖")
st.title("🤖 AI Data Dashboard")
st.write("Welcome to your first Streamlit app! Build AI tools with pure Python.")

# 2. Create a sidebar
with st.sidebar:
    st.header("Settings ⚙️")
    model_choice = st.selectbox("Choose an AI Model:", ["Scikit-Learn", "Transformers", "PyTorch"])
    temperature = st.slider("Model Temperature (Creativity):", 0.0, 1.0, 0.7)
    st.write(f"Using **{model_choice}** with a temperature of **{temperature}**.")

# 3. Main UI Elements
user_input = st.text_area("Enter text for the AI to analyze:", "I love learning about AI and Cloud Computing!")

# 4. The Action Button
if st.button("Run AI Analysis 🚀"):
    if user_input:
        with st.spinner("AI is analyzing your text..."):
            time.sleep(1.5) # Simulating AI processing time
            
            # Fake AI Logic
            word_count = len(user_input.split())
            sentiment = "Positive 😊" if "love" in user_input.lower() else "Neutral 😐"
            
            # Display results beautifully
            st.success("Analysis Complete!")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Word Count", value=word_count)
            with col2:
                st.metric(label="Detected Sentiment", value=sentiment)
                
            st.info(f"**Raw Input:** {user_input}")
    else:
        st.warning("Please enter some text first!")