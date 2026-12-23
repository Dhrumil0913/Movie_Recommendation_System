# 🎬 Movie Recommendation System

A content-based movie recommender built with **Python** and **Streamlit** that suggests 5 similar movies along with their posters fetched live from the TMDB API.

---

## 📸 Demo

### Home Page
![Home Page](images/home_page.png)

### After Selecting a Movie & Clicking Recommend
![Recommendations](images/recommendations.png)

---

## ⚙️ How It Works

```
User selects a movie
        ↓
System finds the movie index in the dataset
        ↓
Cosine Similarity Matrix (similarity.pkl) scores all other movies
        ↓
Top 5 most similar movies are picked
        ↓
Movie IDs (IMDb or TMDB) → TMDB API → Poster Images
        ↓
Results displayed in a 5-column Streamlit layout
```

---

## 🧠 Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.x |
| UI Framework | Streamlit |
| ML Technique | Content-Based Filtering |
| Similarity | Cosine Similarity |
| Poster API | TMDB API |
| Data Storage | Pickle (.pkl) |

---

## 📁 Project Structure

```
Movie_Recommendation_System/
│
├── app.py               # Streamlit app — UI + recommendation logic
├── experiment.py        # IMDb → TMDB ID conversion test script
├── movie_list.pkl       # Preprocessed movie dataset (titles + IDs)
├── similarity.pkl       # Cosine similarity matrix (374 MB, via Git LFS)
├── .gitignore           # Python gitignore
└── images/
    ├── home_page.png        # Screenshot: app before recommendation
    └── recommendations.png  # Screenshot: app after clicking recommend
```

---

## 🚀 Run Locally

### Step 1 — Clone the Repository
```bash
git clone https://github.com/Dhrumil0913/Movie_Recommendation_System.git
cd Movie_Recommendation_System
```

### Step 2 — Install Git LFS & Pull Large Files
> `similarity.pkl` is 374 MB and stored via Git LFS. You must pull it separately.

```bash
git lfs install
git lfs pull
```

> ✅ After this, `similarity.pkl` should be ~374 MB. If it's just a few bytes, LFS pull didn't work — install Git LFS from https://git-lfs.com first.

### Step 3 — Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python -m venv venv
source venv/bin/activate
```

### Step 4 — Install Dependencies
```bash
pip install streamlit requests
```

### Step 5 — Run the App
```bash
streamlit run app.py
```

### Step 6 — Open in Browser
Streamlit will auto-open the app. If it doesn't, go to:
```
http://localhost:8501
```

---

## 🎮 How to Use the App

1. The app loads with a **dropdown menu** containing all movie titles
2. **Type or scroll** to select any movie you like
3. Click the **"Show Recommendation"** button
4. The app shows **5 similar movies** with their posters side by side

---

## 🔍 Features

- 🔎 Search or select any movie from the dropdown
- 🎯 Get **5 content-based recommendations** instantly
- 🖼️ Live **movie posters** fetched from TMDB API
- 🔄 Handles both **IMDb IDs** and **TMDB IDs** automatically
- 📱 Clean responsive **5-column layout**

---

## 🗂️ Dataset & Model

- Dataset contains movie titles and their IDs (IMDb + TMDB format)
- Text features were vectorized and cosine similarity was computed across all movies
- The similarity matrix is stored as `similarity.pkl` and loaded at runtime
- `movie_list.pkl` holds the cleaned movie DataFrame with `title` and `movie_id` columns

---

## 🌐 TMDB API

Posters are fetched using the [TMDB API](https://www.themoviedb.org/documentation/api).

- IMDb IDs (starting with `tt`) are first converted to TMDB IDs using the `/find` endpoint
- TMDB IDs are used directly with the `/movie/{id}` endpoint
- Poster base URL: `https://image.tmdb.org/t/p/w500`

---

## 👤 Author

**Dhrumil**  
GitHub: [@Dhrumil0913](https://github.com/Dhrumil0913)
