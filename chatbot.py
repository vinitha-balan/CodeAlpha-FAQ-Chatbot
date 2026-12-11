
import json
import re
from pathlib import Path

from nltk.stem import PorterStemmer
from nltk.tokenize import RegexpTokenizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

STOP_WORDS = {
    "a", "an", "the", "is", "are", "am", "was", "were", "do", "does", "did",
    "can", "could", "would", "should", "i", "me", "my", "we", "our", "you",
    "your", "it", "this", "that", "to", "for", "of", "in", "on", "at", "and",
    "or", "but", "with", "please", "tell", "know", "want", "how", "what",
    "when", "where", "why", "who", "which", "about", "there", "here"
}

class FAQChatbot:
    """FAQ retrieval chatbot using NLTK preprocessing and TF-IDF cosine similarity."""

    def __init__(self, faq_path, threshold=0.16):
        self.faq_path = Path(faq_path)
        self.threshold = threshold
        self.tokenizer = RegexpTokenizer(r"[A-Za-z0-9']+")
        self.stemmer = PorterStemmer()
        self.faqs = self._load_faqs()
        self.questions = [item["question"] + " " + " ".join(item.get("keywords", []))
                          for item in self.faqs]
        self.vectorizer = TfidfVectorizer(
            tokenizer=self.preprocess,
            token_pattern=None,
            lowercase=True,
            ngram_range=(1, 2)
        )
        self.matrix = self.vectorizer.fit_transform(self.questions)

    def _load_faqs(self):
        with self.faq_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list) or not data:
            raise ValueError("FAQ data must be a non-empty JSON list.")
        return data

    def preprocess(self, text):
        words = self.tokenizer.tokenize(text.lower())
        cleaned = [self.stemmer.stem(word) for word in words
                   if word not in STOP_WORDS and len(word) > 1]
        return cleaned

    def get_answer(self, message):
        query_vector = self.vectorizer.transform([message])
        scores = cosine_similarity(query_vector, self.matrix).flatten()
        best_index = int(scores.argmax())
        confidence = float(scores[best_index])

        if confidence < self.threshold or not self.preprocess(message):
            return {
                "answer": "I'm not fully sure about that question yet. Please rephrase it or contact the IT support team for help.",
                "matched_question": None,
                "confidence": round(confidence, 3),
                "matched": False
            }

        item = self.faqs[best_index]
        return {
            "answer": item["answer"],
            "matched_question": item["question"],
            "category": item.get("category", "General"),
            "confidence": round(confidence, 3),
            "matched": True
        }
