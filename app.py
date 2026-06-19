import streamlit as st
from google import genai
import os

# Configure the page layout and theme
st.set_page_config(page_title="AI Video Content Engine", page_icon="🎬", layout="wide")

# App Header / Styling
st.title("🎬 AI Video Content Engine")
st.caption("A Computer Science Portfolio Project by [Your Name] | Powered by Gemini 2.5 & Streamlit")
st.markdown("---")

# Sidebar for API Configuration
st.sidebar.header("🔑 Configuration")
# Users can paste their own API key, or it can read from environment variables
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password", help="Get a free key from Google AI Studio")

# Layout: Split into Input Controls and Output Display
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("💡 Video Strategy")
    topic = st.text_input("What is your video topic?", placeholder="e.g., The Secret History of Julius Caesar")
    platform = st.selectbox("Target Platform", ["TikTok", "YouTube Shorts", "Instagram Reels"])
    tone = st.select_slider("Video Tone", options=["Informative", "Dramatic", "Funny/Meme", "Suspenseful"])
    
    generate_btn = st.button("Generate Production Blueprint", type="primary")

with col2:
    st.subheader("📋 Production Blueprint")
    
    if generate_btn:
        if not api_key:
            st.error("Please enter your Gemini API Key in the sidebar to run the generator!")
        elif not topic:
            st.warning("Please provide a video topic first.")
        else:
            with st.spinner("Analyzing data and generating script elements..."):
                try:
                    # Initialize the official Google GenAI client
                    client = genai.Client(api_key=api_key)
                    
                    # Construct a structured prompt
                    prompt = f"""
                    You are an expert short-form video producer. Create a highly engaging video production blueprint for {platform}.
                    Topic: {topic}
                    Tone: {tone}
                    
                    Provide the output in exactly this format:
                    ### 🧲 The Hook (First 3 Seconds)
                    [Write a high-retention hook sentence here]
                    
                    ### 📜 Voiceover Script (Under 150 words)
                    [Write the full script text here]
                    
                    ### 🎨 Visual & Animation Prompts (For Alive AI / Image Generators)
                    [Provide 3 specific visual description prompts that the creator can paste into Alive AI or Midjourney to match the script segments]
                    
                    ### 🏷️ Optimized Hashtags
                    [Provide 5 trending hashtags]
                    """
                    
                    # Generate content using the recommended flash model
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=prompt,
                    )
                    
                    # Display the beautiful markdown result
                    st.success("Generation Complete!")
                    st.markdown(response.text)
                    
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
    else:
        st.info("Fill out the strategy form on the left and click 'Generate' to see the magic.")