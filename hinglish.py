import streamlit as st
import joblib

# Load trained model
pipe_lr = joblib.load(open('emotion_classifier_pipe_lr_1.pkl','rb'))

# Emotion to Emoji dictionary
emotions_emoji_dict = {
    "angry": "😠",
    "fear": "😨",
    "happy": "😄",
    "joy": "😂",
    "neutral": "😐",
    "sad": "😢",
    "sadness": "😢",
    "shame": "😳",
    "surprise": "😲"
}

# Emotion colors for styling
emotion_colors = {
    "angry": "#FF6347",      # Red-ish
    "fear": "#8A2BE2",       # Purple
    "happy": "#FFD700",      # Gold
    "joy": "#FFA500",        # Orange
    "neutral": "#A9A9A9",    # Grey
    "sad": "#1E90FF",        # Blue
    "sadness": "#1E90FF",    # Blue
    "shame": "#FF69B4",      # Pink
    "surprise": "#32CD32"    # Green
}

# Streamlit Page Config
st.set_page_config(
    page_title="Emotion & Sentiment Analyzer",
    page_icon="😊",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for background and text
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(to right, #ffecd2, #fcb69f);
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        font-size: 18px;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# App Title
st.markdown("<h1 style='text-align: center; color: #2F4F4F;'>Emotion & Sentiment Analyzer</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #696969;'>Type your text below to detect emotion</h4>", unsafe_allow_html=True)

# Text input
user_input = st.text_area("Enter your text here:", height=150)

# Prediction button
if st.button("Predict Emotion"):
    if user_input.strip() == "":
        st.warning("Please enter some text!")
    else:
        # Make prediction
        prediction = pipe_lr.predict([user_input])[0]
        emoji = emotions_emoji_dict.get(prediction, "")
        color = emotion_colors.get(prediction, "black")
        
        # Display result in a colored card
        st.markdown(
            f"""
            <div style='background-color:{color}; padding:20px; border-radius:15px; text-align:center;'>
                <h2 style='color:white'>Predicted Emotion: {prediction} {emoji}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

# Sidebar info
st.sidebar.header("About this App")
st.sidebar.info(
    """
    This app predicts the **emotion** from your text input.
    - Powered by **Logistic Regression & NLP**
    - Shows emotion with corresponding emoji
    - Built using **Python & Streamlit**
    """
)
