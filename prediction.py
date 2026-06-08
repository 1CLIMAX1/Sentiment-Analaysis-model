import joblib

# Load model
model = joblib.load(r"C:\Users\devan\Desktop\Coding Folders\Python\Positiveway Internship\Sentiment Analaysis model\sentiment_model.joblib")

while True:
    text = input("Enter text: ")

    prediction = model.predict([text])[0]

    if prediction == 1:
        print("Positive 😊")
    else:
        print("Negative 😞")