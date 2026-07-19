from ddgs import DDGS

def get_live_news(sport):
    query = f"{sport} latest news"

    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))

        news = []

        for item in results:
            title = item.get("title", "")
            body = item.get("body", "")
            news.append(f"{title}\n{body}")

        return "\n\n".join(news)

    except Exception as e:
        return f"Error: {e}"