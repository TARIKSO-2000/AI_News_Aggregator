import feedparser

feed = feedparser.parse("https://huggingface.co/blog/feed.xml")

print(f"Number of articles: {len(feed.entries)}")
print(f"Parsing error: {feed.bozo}")

if feed.bozo:
    print(f"Error details: {feed.bozo_exception}")

if feed.entries:
    print(feed.entries[0])