# Configuration Template for Twitter Agent
# Copy this file to config.py and fill in your API credentials

# Gemini API (for AI-powered tweet generation)
# Get your API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY = "your_gemini_api_key_here"

# Twitter API v2 Credentials
# Get these from: https://developer.twitter.com/en/portal/dashboard
TWITTER_API_KEY = "your_twitter_api_key_here"
TWITTER_API_SECRET = "your_twitter_api_secret_here"
TWITTER_ACCESS_TOKEN = "your_twitter_access_token_here"
TWITTER_ACCESS_TOKEN_SECRET = "your_twitter_access_token_secret_here"
TWITTER_BEARER_TOKEN = "your_twitter_bearer_token_here"

# Telegram Bot (for content approval)
# Create a bot with @BotFather on Telegram
TELEGRAM_BOT_TOKEN = "your_telegram_bot_token_here"
TELEGRAM_CHAT_ID = "your_telegram_chat_id_here"  # Your personal chat ID

# Reddit API (for meme fetching)
# Get credentials from: https://www.reddit.com/prefs/apps
REDDIT_CLIENT_ID = "your_reddit_client_id_here"
REDDIT_CLIENT_SECRET = "your_reddit_client_secret_here"
REDDIT_USER_AGENT = "your-app-name/1.0 by your-reddit-username"

# Content Sources
NEWS_SOURCES = [
    "https://feeds.feedburner.com/techcrunch",
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://cointelegraph.com/rss",
    "https://feeds.feedburner.com/oreilly/radar"
]

# Meme Sources - Using subreddit names for direct API access
MEME_SOURCES = [
    "programmingmemes",
    "BlockchainMemes", 
    "ProgrammerHumor"
]

# Target Hashtags
TARGET_HASHTAGS = ["#Blockchain", "#Web3", "#Crypto", "#AI", "#Tech", "#Programming"]

# Growth Settings
MAX_FOLLOW_PER_DAY = 50
MAX_ENGAGEMENT_PER_DAY = 30
TARGET_ACCOUNTS = ["recruiter", "hiring", "blockchain", "developer", "engineer"]

# Enhanced Features
IMGUR_CLIENT_ID = ""  # Optional: Add your Imgur client ID for additional meme sources
MAX_DAILY_POSTS = 8
OPTIMAL_POSTING_HOURS = [9, 13, 17, 20]  # 9 AM, 1 PM, 5 PM, 8 PM

# Fallback tweet templates for when AI is unavailable
MEME_TEMPLATES = [
    "When you see this meme and relate too hard 😅 {hashtags}",
    "Programming life in a nutshell 💻 {hashtags}",
    "Every developer right now: {hashtags}",
    "This hits different when you're debugging at 2 AM 🌙 {hashtags}",
    "Tag a developer who needs to see this 👨‍💻 {hashtags}",
    "The accuracy is painful 😂 {hashtags}"
]

NEWS_TEMPLATES = [
    "Breaking: {title} {hashtags}",
    "Tech Update: {title} {hashtags}",
    "Industry News: {title} {hashtags}"
]