# 🤖 Twitter Automation Agent

An intelligent Twitter bot that automatically discovers, processes, and posts tech content including news articles and programming memes. Features AI-powered tweet generation with Telegram approval workflow.

## ✨ Features

- **Content Discovery**: Fetches tech news and programming memes from multiple sources
- **AI Tweet Generation**: Uses Google Gemini AI with smart fallback templates
- **Telegram Approval**: Review and approve content before posting
- **Image Support**: Posts memes with images from Reddit
- **Growth Automation**: Engages with influencers and follows relevant accounts
- **Rate Limit Safe**: Respects all API limitations

## 🛠️ Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure APIs
```bash
cp config_template.py config.py
# Edit config.py with your API credentials
```

### 3. Get API Keys
- **Twitter**: [Developer Portal](https://developer.twitter.com/en/portal/dashboard)
- **Reddit**: [Apps Page](https://www.reddit.com/prefs/apps)
- **Telegram**: Message [@BotFather](https://t.me/botfather)
- **Gemini**: [AI Studio](https://makersuite.google.com/app/apikey)

## 🚀 Usage

```bash
# Run the main agent (recommended)
python reliable_agent.py

# Or run enhanced version
python improved_agent.py
```

## 📋 Core Files

- `reliable_agent.py` - Main production agent
- `improved_agent.py` - Enhanced version with extra features
- `aggregator.py` - Content fetching from news/Reddit
- `processor.py` - AI tweet generation
- `poster.py` - Twitter posting functionality
- `telegram_approver.py` - Approval workflow
- `growth.py` - Growth automation
- `config_template.py` - Configuration template

## 🔧 Configuration

Edit `config.py` to customize:
- Content sources (news feeds, subreddits)
- Posting schedule and limits
- Target hashtags and accounts
- Growth settings

## 🛡️ Security

- API keys are protected (not uploaded to GitHub)
- Uses `config_template.py` for safe sharing
- Includes approval system for all posts
- Respects rate limits

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.