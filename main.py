import requests
from send_email import send_email
topic="tesla"
api_key="e1ace739fb7c480f8e2ecabbf559a823"
url=f"https://newsapi.org/v2/everything?q={topic}&from=2025-11-25&sortBy=publishedAt&apiKey=e1ace739fb7c480f8e2ecabbf559a823&language=en"
request=requests.get(url)
content=request.json()
body=""
#

for article in content["articles"][:20]:
    subject="Subject: Today's news"
    title = article.get("title")
    description = article.get("description")
    url = article.get("url")

    if title:
        # We use += to add to the existing body string
        body = body + f"{subject}\n{title}\n{description}\n{url}\n\n"
body=body.encode("utf-8")
send_email(message=body)
