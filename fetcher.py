import requests
def get_news(company_name):
    API_KEY = "a548c3d906c54d298e82bc255505739c"
    TOPIC = company_name  

    url = f"https://newsapi.org/v2/everything?q={TOPIC}&apiKey={API_KEY}"
    response = requests.get(url)
    data = response.json()

    # Grab just the titles
    articles = data.get("articles", [])
    return articles

