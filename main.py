import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset
df = pd.read_csv("naive_bayes_dataset.csv")

texts = df["text"]
labels = df["label"]

# Vectorize text
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

# Train model
model = MultinomialNB()
model.fit(X, labels)

print("Model trained successfully!")

# ----- USER INPUT -----
new_text = input("\nType an email to classify:\n>>> ")

# Transform for prediction
vec = vectorizer.transform([new_text])
pred_label = model.predict(vec)[0]

print(f"\nPredicted Category: {pred_label}")

# ----- APPEND TO CSV -----
df_new = pd.DataFrame({"text": [new_text], "label": [pred_label]})
df_new.to_csv("naive_bayes_dataset.csv", mode="a", header=False, index=False)

print("\nSaved to CSV successfully!")
