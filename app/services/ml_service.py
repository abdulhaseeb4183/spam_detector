import joblib
import pandas as pd
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

MODEL_PATH = 'models/spam_model_nb.pkl'
DATA_PATH = 'data/SMSSpamCollection'

class MLService:
    def __init__(self):
        self.model = self._load_or_train_model()

    def _clean_text(self, text):
        return text.lower().strip()

    def _load_or_train_model(self):
        if os.path.exists(MODEL_PATH):
            return joblib.load(MODEL_PATH)
        
        # Train from scratch if model doesn't exist
        if not os.path.exists(DATA_PATH):
            # In a production app, we'd handle this more gracefully
            # For now, let's return a dummy pipeline or raise an error
            print(f"Dataset not found at {DATA_PATH}. Creating directory...")
            os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
            return None # Should handle this in predict
        
        df = pd.read_csv(DATA_PATH, sep='\t', names=['label', 'message'], encoding='latin-1')
        df['label'] = df['label'].map({'ham': 0, 'spam': 1})
        df['message'] = df['message'].apply(self._clean_text)

        pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(stop_words='english', max_features=3000)),
            ('nb', MultinomialNB())
        ])
        
        pipeline.fit(df['message'], df['label'])
        os.makedirs('models', exist_ok=True)
        joblib.dump(pipeline, MODEL_PATH)
        print("New model trained and saved!")
        return pipeline

    def predict_text(self, text):
        if not self.model or not text.strip():
            return "Not Spam", 0.0
        
        pred = self.model.predict([text])[0]
        prob = self.model.predict_proba([text])[0]
        label = "Spam" if pred == 1 else "Not Spam"
        confidence = max(prob) * 100
        return label, confidence

    def predict_batch(self, df):
        if not self.model:
            return df
            
        if 'message' not in df.columns:
            df['message'] = df.iloc[:, 0]  # fallback
            
        df['label'] = df['message'].apply(lambda x: "Spam" if self.model.predict([str(x)])[0] == 1 else "Not Spam")
        df['confidence'] = df['message'].apply(lambda x: max(self.model.predict_proba([str(x)])[0]) * 100)
        df = df.rename(columns={'message': 'text'})
        return df

# Singleton instance
ml_service = MLService()
