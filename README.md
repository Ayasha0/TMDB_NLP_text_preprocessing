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


```bash
tmdb/
├── main.py
├── data_acquisition.py
├── text_preprocessing.py
├── tmdb_dataset.csv
├── requirements.txt
├── .env
└── README.md
```

👇

## 📥 Data Collection (TMDB API Integration)

This project uses the TMDB (The Movie Database) API to fetch top-rated movie data, including titles, descriptions, and genres.

The data is collected using the requests library and stored in a CSV file for further preprocessing.

### 🔐 Environment Setup

To keep the API key secure, this project uses a .env file.

Create a file named .env in the project root and add:
```bash
TMDB_API_KEY=your_api_key_here
TMDB_BASE_URL=https://api.themoviedb.org/3
```

⚠️ Do NOT upload your .env file to GitHub. It is ignored using .gitignore.

### 📡 How Data is Fetched

The function fetch_top_rated_movies() performs the following steps:

1️⃣ Load Environment Variables

* Loads the TMDB API key from .env

* Validates if the key exists

* Stops execution if the key is missing

* This ensures secure and safe API usage.

2️⃣ Fetch Genre Mapping

Before collecting movie data, the program fetches all movie genres:
```bash
Genre ID → Genre Name
28 → Action
18 → Drama
35 → Comedy
```

This mapping helps convert numeric genre IDs into readable names.

3️⃣ Fetch Top-Rated Movies (Pagination)

The TMDB API returns data in pages.

For each page:

Sends request to /movie/top_rated

Extracts:

1. Movie title

2. Movie overview

3. Genre IDs

#### Converts genre IDs to names

Appends data to lists

A delay is added to avoid rate-limit errors:

```bash
time.sleep(0.5)
```

This makes API requests respectful and safe.

4️⃣ Build the Dataset

After collecting all pages, the data is converted into a Pandas DataFrame:
```bash
Column Name	Description
movie_name	Movie title
description	Movie overview text
genre	Comma-separated genre names
```

The dataset is saved as:

tmdb_dataset.csv

### 📁 Output File

The final dataset is stored as:
```bash
tmdb_dataset.csv
```

Example format:
```bash
movie_name,description,genre
The Shawshank Redemption,Two imprisoned men bond...,Drama, Crime
The Dark Knight,Batman raises the stakes...,Action, Crime, Thriller
```

This file is later used for text preprocessing and NLP tasks.

⚙️ Function Used
```bash
fetch_top_rated_movies(pages=10)
```

Parameter	Description
pages	Number of pages to fetch (default: 10)

Each page contains ~20 movies.

```bash
Example:

df = fetch_top_rated_movies(pages=20)

```

This will fetch approximately 400 movies.

### ✅ Benefits of This Approach

Secure API key handling using .env

Automatic genre conversion

Built-in rate limiting

Error handling for failed requests

Clean CSV export

Ready for NLP preprocessing

## 🔄 Text Preprocessing Pipeline

```bash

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

```
