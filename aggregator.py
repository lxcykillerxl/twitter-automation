import feedparser
import requests
from bs4 import BeautifulSoup
import praw
import config
import random

class ContentAggregator:
    def __init__(self):
        # Initialize Reddit API with proper credentials
        try:
            self.reddit = praw.Reddit(
                client_id=config.REDDIT_CLIENT_ID,
                client_secret=config.REDDIT_CLIENT_SECRET,
                user_agent=config.REDDIT_USER_AGENT
            )
            # Test the connection
            self.reddit.user.me()
        except Exception as e:
            print(f"Reddit API initialization failed: {e}")
            self.reddit = None
    
    def fetch_news(self):
        articles = []
        for source in config.NEWS_SOURCES:
            try:
                feed = feedparser.parse(source)
                for entry in feed.entries[:3]:
                    articles.append({
                        "title": entry.title,
                        "link": entry.link,
                        "summary": entry.summary if hasattr(entry, 'summary') else "",
                        "published": entry.published if hasattr(entry, 'published') else "",
                        "source": source
                    })
            except Exception as e:
                print(f"Error fetching from {source}: {e}")
        return articles
    
    def fetch_memes(self):
        memes = []
        if not self.reddit:
            print("Reddit API not available")
            return memes
            
        for subreddit_name in config.MEME_SOURCES:
            try:
                subreddit = self.reddit.subreddit(subreddit_name)
                for submission in subreddit.hot(limit=5):
                    # Check if it's an image URL or Reddit hosted image
                    if (submission.url.endswith(('.jpg', '.png', '.gif', '.jpeg')) or 
                        'i.redd.it' in submission.url or 
                        'i.imgur.com' in submission.url):
                        memes.append({
                            "title": submission.title,
                            "url": submission.url,
                            "permalink": f"https://reddit.com{submission.permalink}",
                            "subreddit": subreddit_name,
                            "score": submission.score
                        })
            except Exception as e:
                print(f"Error fetching memes from r/{subreddit_name}: {e}")
        
        # Sort by score (popularity) and return top memes
        memes.sort(key=lambda x: x.get('score', 0), reverse=True)
        return memes
    
    def get_trending_topics(self):
        # Simplified for this example
        return ["#AIRevolution", "#Web3Development", "#BlockchainInnovation"]