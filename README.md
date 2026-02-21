# 📰 TechFeed CLI

Your personalized, distraction-free tech news dashboard — right in your terminal.

---

## 🚀 How to Run

### Step 1 — Install Python
Make sure Python is installed. Check by running:
```
python --version
```
If not installed, download it from https://python.org

---

### Step 2 — Install dependencies
Open your terminal in this folder and run:
```
pip install -r requirements.txt
```

---

### Step 3 — Get a free API key
1. Go to https://newsapi.org
2. Click **Get API Key** and sign up (free)
3. Copy your API key — you'll paste it when you first run the app

---

### Step 4 — Run the app!
```
python main.py
```

On first launch, it will ask for your API key and role. After that, everything is saved automatically.

---

## 🎯 Features

| Feature | Description |
|---|---|
| Role-based feed | News filtered by your tech role |
| Distraction-free | Clean terminal UI, no ads, no clutter |
| Bookmarks | Save articles to read later |
| Daily digest | Top 5 headlines at a glance |
| Change role | Switch roles anytime from the menu |

---

## 📁 File Overview

| File | What it does |
|---|---|
| `main.py` | Runs the app, handles the menu |
| `feeds.py` | Fetches news from NewsAPI by role |
| `bookmarks.py` | Saves/loads bookmarks to a JSON file |
| `display.py` | Makes the terminal output look nice |
| `config.py` | Saves your API key and role |
| `bookmarks.json` | Auto-created when you save an article |
| `config.json` | Auto-created after setup |

---

## 🛠️ Available Roles

- Web Developer (Frontend)
- Web Developer (Backend)
- Data Scientist
- DevOps Engineer
- Mobile Developer
- Cybersecurity

---

## 💡 Tips

- Run `python main.py` every morning for your daily digest
- Bookmark articles to read later without losing focus
- You can change your role anytime from the menu (Option 4)
