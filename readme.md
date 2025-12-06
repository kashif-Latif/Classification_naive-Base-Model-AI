📨 Naive Bayes Email Classifier

This project is a simple text-classification script that uses Naive Bayes and bag-of-words vectorization to classify emails (or any text) into categories.

The script trains a Multinomial Naive Bayes model using scikit-learn, predicts the category of new input text, and then appends the new labeled sample to the dataset for future training.📨 Naive Bayes Email Classifier

This project is a simple text-classification script that uses Naive Bayes and bag-of-words vectorization to classify emails (or any text) into categories.

The script trains a Multinomial Naive Bayes model using scikit-learn, predicts the category of new input text, and then appends the new labeled sample to the dataset for future training.



🚀 Features

Loads a dataset from naive_bayes_dataset.csv

Converts text into numerical vectors using CountVectorizer

Trains a Multinomial Naive Bayes classifier

Accepts new user input and predicts its category

Automatically appends the new text + predicted label back into the dataset

Easy to extend for spam detection, sentiment analysis, categorization, etc.

📁 Project Structure

.
├── naive_bayes_dataset.csv     # Dataset containing "text" and "label" columns
├── classifier.py               # Main script (your code)
└── README.md                   # Documentation

📦 Requirements

pip install pandas scikit-learn


▶️ How to Run
text,label
"Example email text","spam"
"Another message","ham"

