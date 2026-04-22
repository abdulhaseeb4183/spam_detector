# SpamGuard AI - Professional Spam Detection System

SpamGuard AI is a modern, modular Flask-based web application designed to detect spam in real-time text and bulk CSV files using Machine Learning (Naive Bayes).

## 🚀 Features

- **Real-Time Detection**: Paste and classify messages instantly.
- **Bulk Processing**: Upload CSV files for mass spam analysis.
- **Dynamic Dashboard**: Live-updating activity feed powered by a JSON API.
- **Modular Architecture**: Built with Flask Blueprints and a Service Layer pattern.
- **Professional UI**: Clean, responsive SaaS-style design using Inter typography.
- **User Authentication**: Secure Login/Registration system.

## 🛠️ Tech Stack

- **Backend**: Python, Flask, Flask-SQLAlchemy, Flask-Login
- **Frontend**: Bootstrap 5, FontAwesome 6, Vanilla JavaScript (Fetch API)
- **ML Engine**: Scikit-Learn (Multinomial Naive Bayes), Pandas, Joblib
- **Database**: SQLite (SQLAlchemy ORM)

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/spam_detector.git
   cd spam_detector
   ```

2. **Set up a virtual environment** (Recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment**:
   Create a `.env` file in the root directory:
   ```env
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=sqlite:///database.db
   ```

## 🚀 Running the App

```bash
python run.py
```
The app will be available at `http://127.0.0.1:5000`.

## 📂 Project Structure

- `app/`: Core application logic (Routes, Models, Services)
- `static/`: CSS, JS, and image assets
- `templates/`: HTML templates
- `models/`: Trained ML models (Pickle files)
- `run.py`: Application entry point

## 📜 License

Distributed under the MIT License.
