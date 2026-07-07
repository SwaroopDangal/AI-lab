from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import pandas as pd
import pickle

df = pd.read_csv("bbc_news_dataset.csv")
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

def classify_and_recommend_news(article, top_n=3):
    
    # Extract vectorizer from pipeline
    vectorizer = model.named_steps["tfidfvectorizer"]
    X_tfidf = vectorizer.transform(df["Text"])


    # Predict category
    predicted_category = model.predict([article])[0]

    # Convert article to TF-IDF vector
    article_vector = vectorizer.transform([article])

    # Get indices of articles in predicted category
    category_indices = df[df["Category"] == predicted_category].index

    # Compute cosine similarity
    similarities = cosine_similarity(
        article_vector,
        X_tfidf[category_indices]
    ).flatten()

    # Top N recommendations
    top_indices = similarities.argsort()[-top_n:][::-1]

    recommendations = (
    df.iloc[category_indices[top_indices]][["ArticleId", "Text"]]
    .to_dict(orient="records")
    )

    return predicted_category, recommendations