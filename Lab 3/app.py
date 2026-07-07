import streamlit as st
import ClassificationAndRecommendation as cr



st.title("News Article Classfication & Recommendation System")

user_input = st.text_input("Enter a news article:")

if user_input:
    predicted_category, recommendations = cr.classify_and_recommend_news(user_input)

    st.subheader("Prediction")
    st.success(f"Predicted Category: **{predicted_category}**")

    st.subheader("Recommended Articles")    

    for i, rec in enumerate(recommendations, start=1):
        st.write(f"Article {rec['ArticleId']} :- {rec['Text']}**")
   


