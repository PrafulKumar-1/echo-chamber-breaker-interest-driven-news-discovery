import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import random

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

# Sample News Articles (Title and Content)
articles = {
    "Article 1": "Climate change is a serious threat. We must act now to reduce emissions and transition to renewable energy sources. The science is clear.",
    "Article 2": "Economic growth depends on deregulation and lower taxes. Government intervention stifles innovation and job creation.",
    "Article 3": "The latest advancements in artificial intelligence are revolutionizing healthcare. AI-powered diagnostics are improving patient outcomes.",
    "Article 4": "Concerns are growing about the potential risks of AI. Ethical considerations and safety measures are crucial to prevent unintended consequences.",
    "Article 5": "Investing in education is essential for a prosperous future. We need to improve teacher training and increase funding for schools.",
    "Article 6": "School choice programs empower parents and improve educational outcomes. Competition drives innovation and accountability.",
    "Article 7": "Renewable energy sources are becoming increasingly cost-effective. Solar and wind power are creating new jobs and reducing our reliance on fossil fuels.",
    "Article 8": "Fossil fuels remain a vital part of the energy mix. A transition to renewables must be gradual and carefully managed.",
    "Article 9": "The stock market is booming. Investors are optimistic about the future of the economy.",
    "Article 10": "Inflation is a growing concern. The Federal Reserve may need to raise interest rates to curb price increases."
}

# User Interests (Example)
user_interests = ["climate change", "renewable energy", "artificial intelligence"]

def recommend_articles(articles, user_interests, num_recommendations=3, exploration_factor=0.3):
    """
    Recommends news articles based on user interests, with a degree of exploration.

    Args:
        articles (dict): A dictionary of articles (title: content).
        user_interests (list): A list of user interests (keywords).
        num_recommendations (int): The number of articles to recommend.
        exploration_factor (float): The probability of recommending an article outside the user's direct interests.

    Returns:
        list: A list of recommended article titles.
    """

    # Preprocessing
    stop_words = set(stopwords.words('english'))
    def preprocess(text):
        text = text.lower()
        tokens = word_tokenize(text)
        tokens = [w for w in tokens if not w in stop_words and w.isalnum()]
        return " ".join(tokens)

    processed_articles = {title: preprocess(content) for title, content in articles.items()}
    processed_interests = preprocess(" ".join(user_interests))

    # TF-IDF Vectorization
    vectorizer = TfidfVectorizer()
    article_vectors = vectorizer.fit_transform(processed_articles.values())
    interest_vector = vectorizer.transform([processed_interests])

    # Calculate Cosine Similarity
    similarities = cosine_similarity(interest_vector, article_vectors).flatten()

    # Rank Articles
    ranked_articles = sorted(processed_articles.keys(), key=lambda title: similarities[list(processed_articles.keys()).index(title)], reverse=True)

    # Recommendation with Exploration
    recommendations = []
    for i in range(num_recommendations):
        if random.random() < exploration_factor:
            # Explore: Recommend a random article
            available_articles = [article for article in articles.keys() if article not in recommendations]
            if available_articles:
                recommendation = random.choice(available_articles)
                recommendations.append(recommendation)
        else:
            # Exploit: Recommend the most relevant article
            for article in ranked_articles:
                if article not in recommendations:
                    recommendations.append(article)
                    break # Add only the top relevant article for this iteration

    return recommendations

# Generate Recommendations
recommended_articles = recommend_articles(articles, user_interests)

# Print Recommendations
print("Recommended Articles:")
for article in recommended_articles:
    print(f"- {article}")