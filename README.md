# 🎭 Emotion & Sentiment Analyzer  

An intelligent **Emotion Detection System** that predicts human emotions from text using **Natural Language Processing (NLP)** and **Machine Learning**.  
This project consists of two main parts:  
1️⃣ A **training script** that builds and saves the ML model.  
2️⃣ A **Streamlit web app** that performs real-time emotion prediction and visualization.

---

## 🌟 Overview  

Understanding emotions from text is a key task in sentiment analysis and psychological AI.  
This project uses text preprocessing, feature extraction, and supervised learning to classify emotions such as *Happy, Sad, Angry, Fear, Joy, Shame,* and *Surprise.*  

It demonstrates how data science and machine learning can be integrated with simple user interfaces to make AI accessible and interactive.

---

## 🚀 Features  

- 🧠 Predicts emotions like **Happy, Sad, Angry, Fear, Neutral, Joy, Shame, Surprise**  
- 😄 Displays corresponding **emoji and color-coded emotion cards**  
- 💻 **Streamlit Web App** for instant user interaction  
- 🧹 Text cleaning using **NeatText** (removes stopwords, usernames, etc.)  
- 🧩 **CountVectorizer + Logistic Regression** pipeline for classification  
- 📊 Visual insights with **Seaborn** and **Matplotlib**  
- 💾 Trained model stored as `.pkl` file for reuse  

---

## 🧠 Technologies Used  

| Category | Tools / Libraries |
|-----------|------------------|
| Language | Python 3.x |
| Frontend | Streamlit |
| ML / NLP | Scikit-learn, NeatText |
| Data Handling | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Model Saving | Joblib |

---

## 📂 Project Structure  

```
Emotion-Text-Detection/
│
├── app.py                         # Streamlit web app for emotion prediction
├── model_training.py              # Model training script
├── emotion_classifier_pipe_lr_1.pkl  # Trained Logistic Regression model
├── emotion_dataset_raw.csv        # Dataset used for training
├── requirements.txt               # List of dependencies
└── README.md                      # Project documentation
```

---

## ⚙️ Installation & Setup  

### 1️⃣ Clone the Repository  
```bash
git clone https://github.com/YOUR_USERNAME/Emotion-Text-Detection.git
cd Emotion-Text-Detection
```

### 2️⃣ Install Dependencies  
```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Streamlit App  
```bash
streamlit run app.py
```

Your app will open automatically at 👉 [http://localhost:8501](http://localhost:8501)

---

## 📘 How It Works  

1. **Data Preprocessing**  
   - Removes user handles, stopwords, and unnecessary characters using NeatText.  
   - Cleans the text for accurate vectorization.

2. **Feature Extraction**  
   - Converts text into numerical features using **CountVectorizer** or **TF-IDF Vectorizer**.

3. **Model Training**  
   - Trains models like **Logistic Regression**, **SVM**, and **Random Forest** on labeled emotion data.  
   - Evaluates using accuracy score and classification report.

4. **Model Saving**  
   - The best performing model (Logistic Regression) is saved as a `.pkl` file using **Joblib**.

5. **Web App Interface**  
   - Streamlit UI takes user input and displays emotion prediction with emoji and color background.

---

## 🧩 Example  

**Input:**  
> "I am so excited to start my new job today!"  

**Output:**  
> Predicted Emotion: *Happy 😄*  

Background color will automatically change according to the predicted emotion.

---

## 📊 Model Performance  

- **Algorithm:** Logistic Regression  
- **Vectorizer:** CountVectorizer  
- **Accuracy:** ~90% (depends on dataset split)  
- **Dataset:** `emotion_dataset_raw.csv`

---

## 🛠 Future Improvements  

- Add **deep learning models (LSTM / BERT)**  
- Include **multilingual emotion detection**  
- Provide **sentiment intensity scores**  
- Enhance **visual analytics dashboard**

---

## 💡 Use Cases  

- Social media monitoring  
- Customer feedback analysis  
- Chatbot emotion understanding  
- Mental health text screening  
- Sentiment-based recommendation systems

---

## 🧑‍💻 Author  

**Rizul Thakur**  
🎓 B.Tech (CSE - AI & ML)  
📍 Jawaharlal Nehru Government Engineering College, Sundernagar  
💬 Passionate about AI, ML, and building intelligent systems  

---

## 🪪 License  

This project is released under the **MIT License** — free to use and modify with proper credit.

---

## 🧷 Quick Commands  

| Task | Command |
|------|----------|
| Install dependencies | `pip install -r requirements.txt` |
| Run Streamlit app | `streamlit run app.py` |
| Retrain model | `python model_training.py` |
