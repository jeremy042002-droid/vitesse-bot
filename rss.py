import feedparser

feed = feedparser.parse(
    "https://www.voetbalprimeur.nl/rss/nieuws"
)

print("Aantal artikelen:", len(feed.entries))

for article in feed.entries[:10]:
    print(article.title)