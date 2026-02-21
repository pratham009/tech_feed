import requests

# Each role maps to a list of search keywords
# When you fetch news, only articles matching these keywords will appear
ROLE_KEYWORDS = {
    "Web Developer (Frontend)": ["javascript", "css", "react", "vue", "html", "frontend", "typescript", "nextjs"],
    "Web Developer (Backend)": ["nodejs", "python backend", "api", "database", "django", "fastapi", "rest api", "backend"],
    "Data Scientist": ["machine learning", "data science", "python", "pandas", "tensorflow", "AI model", "deep learning"],
    "DevOps Engineer": ["docker", "kubernetes", "CI/CD", "cloud", "AWS", "terraform", "linux", "deployment"],
    "Mobile Developer": ["flutter", "react native", "android", "ios", "swift", "kotlin", "mobile app"],
    "Cybersecurity": ["cybersecurity", "vulnerability", "hacking", "encryption", "data breach", "security patch"],
}


def get_roles():
    """Return a list of available roles."""
    return list(ROLE_KEYWORDS.keys())


def fetch_news(role, api_key, max_articles=10):
    """
    Fetch news articles for a given role using NewsAPI.
    
    - role: the selected role (e.g., 'Data Scientist')
    - api_key: your NewsAPI key
    - max_articles: how many articles to return
    """
    keywords = ROLE_KEYWORDS.get(role, [])
    
    if not keywords:
        return []

    # Join keywords with OR so we get articles matching any keyword
    query = " OR ".join(keywords)

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "language": "en",
        "sortBy": "publishedAt",   # Latest articles first
        "pageSize": max_articles,
        "apiKey": api_key,
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  # Raise error if request failed
        data = response.json()

        articles = data.get("articles", [])
        return articles

    except requests.exceptions.ConnectionError:
        print("[ERROR] No internet connection. Please check your network.")
        return []
    except requests.exceptions.HTTPError as e:
        print(f"[ERROR] API error: {e}")
        return []
    except Exception as e:
        print(f"[ERROR] Something went wrong: {e}")
        return []
