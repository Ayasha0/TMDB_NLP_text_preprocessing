# 🎬 TMDB Movie Text Preprocessing (NLP Project)

This project collects movie data from the TMDB API and applies Natural Language Processing (NLP) techniques to clean and preprocess movie descriptions for analysis and machine learning.

---

## 📌 Project Overview

The main goal of this project is to:

- Fetch top-rated movies from TMDB
- Clean movie descriptions
- Apply NLP preprocessing
- Prepare data for classification and analysis

---

## ✨ Features

- Fetch movie data using TMDB API
- Convert genre IDs to names
- Clean raw text
- Apply NLP preprocessing steps
- Export cleaned data to CSV

---

## 📁 Project Structure

tmdb/
├── main.py
├── data_acquisition.py
├── text_preprocessing.py
├── tmdb_dataset.csv
├── requirements.txt
├── .env
└── README.md


---

## 🔄 Text Preprocessing Pipeline

The following steps are applied to movie descriptions:

Raw Text
↓
Lowercase
↓
HTML / URL Removal
↓
Contractions
↓
Punctuation & Emoji Removal
↓
Tokenization
↓
Chat Expansion
↓
Spell Check
↓
Stopwords Removal
↓
Lemmatization
↓
Final Clean Text


📊 Add your diagram here:



---

## 🚀 Installation

### 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd tmdb
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Requirements
pip install -r requirements.txt
⚙️ Setup TMDB API Key
Create a .env file:

TMDB_API_KEY=your_api_key_here
TMDB_BASE_URL=https://api.themoviedb.org/3
▶️ Usage
Run the project:

python main.py
This will:

Fetch movie data

Preprocess descriptions

Save cleaned data to CSV

📄 Output Format
The final dataset contains:

Column	Description
movie_name	Movie title
description	Cleaned text
genre	Movie genres
Example:

The Dark Knight | batman fight crime joker chaos | Action, Crime
🛠️ Libraries Used
Python

Requests

Pandas

NLTK

spaCy

Emoji

Autocorrect

python-dotenv

⚠️ Notes
TMDB API has rate limits.

Use small page values for testing.

Preprocessing steps can be customized.