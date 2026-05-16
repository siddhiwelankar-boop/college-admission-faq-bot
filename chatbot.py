import json
import nltk
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

with open('data/faqs.json', 'r') as f:
    faqs = json.load(f)

stop_words = set(stopwords.words('english'))
stemmer = PorterStemmer()

def preprocess(text):
    tokens = nltk.word_tokenize(text.lower())
    tokens = [stemmer.stem(t) for t in tokens if t.isalpha() and t not in stop_words]
    return ' '.join(tokens)

questions = [preprocess(f['question']) for f in faqs]
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(questions)

def get_response(user_input):
    processed = preprocess(user_input)
    user_vec = vectorizer.transform([processed])
    scores = cosine_similarity(user_vec, tfidf_matrix)[0]
    best_idx = np.argmax(scores)
    best_score = scores[best_idx]
    if best_score < 0.1:
        return "Sorry, I didn't understand that. Please contact the admissions office.", best_score
    return faqs[best_idx]['answer'], best_score