import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('model/learning_model.pkl', 'rb'))

st.title("🎓 Learning Style Recommendation Engine")
st.markdown("Enter your study pattern to get personalized learning style!")

# Inputs
video_time = st.slider("Minutes spent watching videos", 0, 300, 60)
article_time = st.slider("Minutes spent reading articles", 0, 300, 60)
podcast_time = st.slider("Minutes spent listening to podcasts", 0, 300, 60)
quiz_score = st.slider("Quiz Score (out of 100)", 0, 100, 50)

if st.button("Predict Learning Style"):
    input_data = np.array([[video_time, article_time, podcast_time, quiz_score]])
    prediction = model.predict(input_data)[0]

    # Style-wise content
    style_resources = {
        "Visual": ["🎥 YouTube Videos", "🧠 Mind Maps", "📊 Infographics"],
        "Auditory": ["🎧 Podcasts", "🎙️ Recorded Lectures", "Group Discussions"],
        "Reading/Writing": ["📚 Articles", "📝 Notes", "📖 PDFs"],
        "Kinesthetic": ["🧪 Experiments", "🎮 Interactive Tools", "🧩 Simulations"]
    }

    st.success(f"✅ Your Learning Style: **{prediction}**")
    st.markdown("### Recommended Learning Resources:")
    for item in style_resources[prediction]:
        st.write(f"- {item}")
