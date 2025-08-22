# 🤖 AI-Powered Twitter Agent

An intelligent Twitter bot that automatically discovers, processes, and posts tech content including news articles, programming memes, and trending repositories. Features AI-powered tweet generation with smart fallbacks, Telegram-based content approval, and comprehensive growth automation.

## ✨ Features

### 🎯 Content Discovery
- **Tech News**: Fetches from TechCrunch, CoinDesk, CoinTelegraph, and O'Reilly
- **Programming Memes**: Sources from Reddit (r/programmingmemes, r/ProgrammerHumor, r/BlockchainMemes)
- **GitHub Trending**: Discovers popular repositories
- **Dev.to Articles**: Trending programming content

### 🧠 AI-Powered Generation
- **Smart Tweet Creation**: Uses Google Gemini AI for engaging tweet generation
- **Fallback Templates**: Works even when AI APIs are unavailable
- **Hashtag Optimization**: Automatically selects relevant hashtags
- **Content-Type Specific**: Different strategies for news, memes, and repos

### 📱 Telegram Integration
- **Content Approval**: Review and approve content before posting
- **Real-time Notifications**: Get notified of new content discoveries
- **Edit Support**: Modify tweets before posting
- **Rejection Handling**: Skip unwanted content

### 🚀 Growth Automation
- **Smart Scheduling**: Posts at optimal engagement times
- **Influencer Engagement**: Automatically engages with tech influencers
- **Strategic Following**: Follows relevant accounts in your niche
- **Rate Limit Compliance**: Respects Twitter API limits

### 🔧 Reliability Features
- **Health Monitoring**: Regular system status checks
- **Error Recovery**: Graceful handling of API failures
- **Daily Limits**: Prevents spam with configurable post limits
- **Comprehensive Logging**: Detailed activity tracking

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- Twitter Developer Account
- Reddit API Access
- Telegram Bot
- Google Gemini API Key

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/twitter-agent.git
cd twitter-agent
```

### 2. Install Dependencies
```bash
pip install tweepy praw google-generativeai apscheduler pytz requests beautifulsoup4 feedparser
```

### 3. Configure API Keys
```bash
# Copy the template and add your API keys
cp config_template.py config.py
# Edit config.py with your API credentials
```

### 4. Set Up APIs

#### Twitter API
1. Go to [Twitter Developer Portal](https://developer.twitter.com/en/portal/dashboard)
2. Create a new app and generate API keys
3. Add keys to `config.py`

#### Reddit API
1. Go to [Reddit Apps](https://www.reddit.com/prefs/apps)
2. Create a new application
3. Add client ID and secret to `config.py`

#### Telegram Bot
1. Message [@BotFather](https://t.me/botfather) on Telegram
2. Create a new bot with `/newbot`
3. Get your chat ID by messaging [@userinfobot](https://t.me/userinfobot)
4. Add bot token and chat ID to `config.py`

#### Google Gemini API
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Generate an API key
3. Add to `config.py`

## 🚀 Usage

### Basic Usage
```bash
# Run the reliable agent (recommended)
python reliable_agent.py

# Or run the enhanced agent with additional features
python improved_agent.py
```

### Testing Components
```bash
# Test meme fetching
python test_memes.py

# Test image posting
python test_poster.py

# Test enhanced features
python enhanced_features.py
```

## 📋 Configuration Options

### Content Sources
Customize news sources and subreddits in `config.py`:
```python
NEWS_SOURCES = [
    "https://feeds.feedburner.com/techcrunch",
    "https://your-custom-rss-feed.com"
]

MEME_SOURCES = [
    "programmingmemes",
    "your-favorite-subreddit"
]
```

### Posting Schedule
Configure optimal posting times:
```python
OPTIMAL_POSTING_HOURS = [9, 13, 17, 20]  # 9 AM, 1 PM, 5 PM, 8 PM
MAX_DAILY_POSTS = 8
```

### Growth Settings
Adjust engagement and following limits:
```python
MAX_FOLLOW_PER_DAY = 50
MAX_ENGAGEMENT_PER_DAY = 30
TARGET_ACCOUNTS = ["recruiter", "hiring", "blockchain", "developer"]
```

## 🔄 How It Works

1. **Content Discovery**: Agent fetches content from configured sources every 3 hours
2. **AI Processing**: Generates engaging tweets using Gemini AI or fallback templates
3. **Telegram Approval**: Sends content to your Telegram for review
4. **Automated Posting**: Posts approved content to Twitter with optimal timing
5. **Growth Activities**: Engages with influencers and follows relevant accounts
6. **Health Monitoring**: Regular system checks ensure smooth operation

## 📊 Agent Versions

### `reliable_agent.py` (Recommended)
- ✅ Comprehensive error handling
- ✅ Fallback systems for API failures
- ✅ Simplified, stable operation
- ✅ Perfect for production use

### `improved_agent.py`
- ✅ All reliable_agent features
- ✅ Enhanced content sources (Dev.to, GitHub)
- ✅ Advanced hashtag optimization
- ✅ Engagement analytics

### `agent.py` (Original)
- ✅ Basic functionality
- ✅ Simple setup
- ⚠️ Limited error handling

## 🛡️ Security Features

- **API Key Protection**: Sensitive data excluded from repository
- **Rate Limit Compliance**: Respects all API limitations
- **Error Isolation**: Failures in one component don't crash the system
- **Approval System**: Human oversight for all posted content

## 📈 Performance Optimization

### Content Quality
- AI-generated tweets for better engagement
- Optimal hashtag selection
- Content-type specific strategies
- Trending topic integration

### Timing Optimization
- Posts during peak engagement hours
- Avoids spam with daily limits
- Smart scheduling based on audience activity

### Growth Strategy
- Targets relevant accounts in tech/blockchain space
- Engages with industry influencers
- Builds authentic follower base

## 🔧 Troubleshooting

### Common Issues

#### Gemini API Rate Limits
- **Solution**: Agent automatically uses fallback templates
- **Prevention**: Consider upgrading API plan for higher limits

#### Reddit API Connection
- **Check**: Verify Reddit credentials in `config.py`
- **Test**: Run `python test_memes.py`

#### Twitter Posting Failures
- **Check**: Ensure Twitter API v2 access
- **Verify**: Test with `python test_poster.py`

#### Telegram Not Receiving Messages
- **Check**: Verify bot token and chat ID
- **Test**: Message your bot directly first

### Debug Mode
Enable detailed logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

- Use responsibly and comply with Twitter's Terms of Service
- Respect rate limits and API guidelines
- Monitor your bot's activity regularly
- This tool is for educational and legitimate marketing purposes only

## 🤝 Support

- 📧 Create an issue for bug reports
- 💡 Submit feature requests via GitHub Issues
- 📖 Check the [TROUBLESHOOTING.md](TROUBLESHOOTING.md) guide

## 🌟 Acknowledgments

- Twitter API for social media integration
- Reddit API for meme content
- Google Gemini for AI-powered generation
- Telegram Bot API for approval workflow

---

**Made with ❤️ for the developer community**