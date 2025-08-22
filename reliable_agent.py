#!/usr/bin/env python3

import random
import logging
import pytz
import time
from datetime import datetime, timedelta
from apscheduler.schedulers.blocking import BlockingScheduler
from aggregator import ContentAggregator
from processor import ContentProcessor
from telegram_approver import TelegramApprover
from poster import TwitterPoster
from growth import GrowthEngine
import config

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ReliableTwitterAgent:
    def __init__(self):
        self.aggregator = ContentAggregator()
        self.processor = ContentProcessor()
        self.approver = TelegramApprover()
        self.poster = TwitterPoster()
        self.growth_engine = GrowthEngine()
        
        # Set timezone explicitly
        self.scheduler = BlockingScheduler(timezone=pytz.utc)
        self.pending_approvals = {}
        self.daily_post_count = 0
        self.last_reset = datetime.now()
        self.max_daily_posts = getattr(config, 'MAX_DAILY_POSTS', 8)
        
    def reset_daily_counters(self):
        """Reset daily counters if needed"""
        now = datetime.now()
        time_diff = (now - self.last_reset).total_seconds()
        if time_diff >= 86400:  # 24 hours in seconds
            self.daily_post_count = 0
            self.last_reset = now
            logger.info("Daily counters reset")
    
    def generate_fallback_tweet(self, content_type, source_data):
        """Generate tweets without AI when API is unavailable"""
        try:
            hashtags = random.sample(config.TARGET_HASHTAGS, 2)
            hashtag_str = " ".join(hashtags)
            
            if content_type == "news":
                templates = getattr(config, 'NEWS_TEMPLATES', [
                    "Breaking: {title} {hashtags}",
                    "Tech Update: {title} {hashtags}",
                    "Industry News: {title} {hashtags}"
                ])
                
                template = random.choice(templates)
                title = source_data.get('title', 'Tech News')
                
                # Ensure tweet fits in 280 characters
                max_title_length = 200  # Leave room for hashtags and link
                if len(title) > max_title_length:
                    title = title[:max_title_length-3] + "..."
                
                tweet_text = template.format(title=title, hashtags=hashtag_str)
                
                # Add link if there's space
                link = source_data.get('link', '')
                if link and len(tweet_text) + len(link) + 1 <= 280:
                    tweet_text += f" {link}"
                
                return tweet_text
                
            elif content_type == "meme":
                templates = getattr(config, 'MEME_TEMPLATES', [
                    "Programming life in a nutshell 💻 {hashtags}",
                    "Every developer right now: {hashtags}",
                    "The accuracy is painful 😂 {hashtags}"
                ])
                
                template = random.choice(templates)
                return template.format(hashtags=hashtag_str)
                
        except Exception as e:
            logger.error(f"Error generating fallback tweet: {e}")
            return f"Tech content update {' '.join(random.sample(config.TARGET_HASHTAGS, 2))}"
    
    def find_and_process_content(self):
        """Reliable content discovery with comprehensive error handling"""
        logger.info("Searching for new content...")
        
        self.reset_daily_counters()
        
        if self.daily_post_count >= self.max_daily_posts:
            logger.info("Daily post limit reached, skipping content discovery")
            return
        
        processed_content = []
        
        try:
            # Fetch news articles
            news_articles = self.aggregator.fetch_news()
            logger.info(f"Found {len(news_articles)} news articles")
            
            # Process 1-2 news articles
            if news_articles:
                for article in random.sample(news_articles, min(2, len(news_articles))):
                    try:
                        # Try AI generation first, fallback to template
                        try:
                            tweet_text = self.processor.generate_tweet(article)
                        except Exception as ai_error:
                            logger.warning(f"AI generation failed, using fallback: {ai_error}")
                            tweet_text = self.generate_fallback_tweet("news", article)
                        
                        processed_content.append({
                            "type": "news",
                            "text": tweet_text,
                            "source": article
                        })
                        logger.info(f"Processed news article: {article['title'][:50]}...")
                        
                    except Exception as e:
                        logger.error(f"Error processing news article: {e}")
                        continue
            
        except Exception as e:
            logger.error(f"Error fetching news: {e}")
        
        try:
            # Fetch memes
            memes = self.aggregator.fetch_memes()
            logger.info(f"Found {len(memes)} memes")
            
            # Process 1-2 memes
            if memes:
                for meme in random.sample(memes, min(2, len(memes))):
                    try:
                        # Try AI generation first, fallback to template
                        try:
                            meme_tweet = self.processor.generate_meme_tweet(meme)
                            tweet_text = meme_tweet["text"]
                            image_url = meme_tweet["image_url"]
                        except Exception as ai_error:
                            logger.warning(f"AI meme generation failed, using fallback: {ai_error}")
                            tweet_text = self.generate_fallback_tweet("meme", meme)
                            image_url = meme.get('url', '')
                        
                        processed_content.append({
                            "type": "meme",
                            "text": tweet_text,
                            "image_url": image_url,
                            "source": meme
                        })
                        logger.info(f"Processed meme: {meme['title'][:50]}...")
                        
                    except Exception as e:
                        logger.error(f"Error processing meme: {e}")
                        continue
            
        except Exception as e:
            logger.error(f"Error fetching memes: {e}")
        
        # Send for approval
        for content in processed_content:
            try:
                content_id = self.approver.send_for_approval(content)
                if content_id:
                    self.pending_approvals[content_id] = content
                    logger.info(f"Sent {content['type']} content for approval (ID: {content_id})")
                else:
                    logger.warning(f"Failed to send {content['type']} content for approval")
            except Exception as e:
                logger.error(f"Error sending content for approval: {e}")
        
        logger.info(f"Content discovery completed. Processed {len(processed_content)} items.")
    
    def check_approvals(self):
        """Enhanced approval checking with better error handling"""
        logger.info("Checking for approvals...")
        
        try:
            result = self.approver.check_updates()
            if result:
                status = result.get("status")
                content = result.get("content")
                content_id = result.get("content_id")
                
                if status == "approved":
                    try:
                        tweet_id = self.poster.post_tweet(content)
                        if tweet_id:
                            self.daily_post_count += 1
                            logger.info(f"✅ Posted {content.get('type', 'unknown')} tweet (ID: {tweet_id})")
                        else:
                            logger.error("❌ Failed to post tweet")
                    except Exception as e:
                        logger.error(f"Error posting tweet: {e}")
                    
                    # Remove from pending approvals
                    if content_id in self.pending_approvals:
                        del self.pending_approvals[content_id]
                
                elif status == "rejected":
                    logger.info(f"❌ Rejected {content.get('type', 'unknown')} tweet")
                    if content_id in self.pending_approvals:
                        del self.pending_approvals[content_id]
                
                elif status == "edited":
                    logger.info(f"✏️ Edited {content.get('type', 'unknown')} tweet")
                    if content_id in self.pending_approvals:
                        self.pending_approvals[content_id] = content
                        
        except Exception as e:
            logger.error(f"Error checking approvals: {e}")
    
    def run_growth_activities(self):
        """Enhanced growth activities with rate limiting"""
        logger.info("Running growth activities...")
        
        try:
            self.reset_daily_counters()
            self.growth_engine.run_growth_campaign()
            
            # Add delay to avoid rate limiting
            time.sleep(2)
            
        except Exception as e:
            logger.error(f"Error running growth activities: {e}")
    
    def health_check(self):
        """Perform system health check"""
        logger.info("🔍 Performing health check...")
        
        try:
            # Check Reddit API
            if hasattr(self.aggregator, 'reddit') and self.aggregator.reddit:
                logger.info("✅ Reddit API: Connected")
            else:
                logger.warning("❌ Reddit API: Disconnected")
            
            # Check pending approvals count
            pending_count = len(self.pending_approvals)
            logger.info(f"📋 Pending approvals: {pending_count}")
            
            # Check daily post count
            logger.info(f"📊 Daily posts: {self.daily_post_count}/{self.max_daily_posts}")
            
            # Check current time
            current_hour = datetime.now().hour
            optimal_hours = getattr(config, 'OPTIMAL_POSTING_HOURS', [9, 13, 17, 20])
            
            if current_hour in optimal_hours:
                logger.info("⏰ Current time is optimal for posting")
            else:
                logger.info(f"⏰ Current hour: {current_hour}, optimal hours: {optimal_hours}")
                
        except Exception as e:
            logger.error(f"Error in health check: {e}")
    
    def start(self):
        logger.info("🚀 Starting Reliable Twitter Agent...")
        
        # Schedule content discovery (every 3 hours)
        self.scheduler.add_job(
            self.find_and_process_content,
            'interval',
            hours=3,
            id='content_discovery',
            timezone=pytz.utc
        )
        
        # Schedule approval checks (every 3 minutes)
        self.scheduler.add_job(
            self.check_approvals,
            'interval',
            minutes=3,
            id='approval_checks',
            timezone=pytz.utc
        )
        
        # Schedule growth activities (twice daily)
        self.scheduler.add_job(
            self.run_growth_activities,
            'cron',
            hour='10,18',  # 10 AM and 6 PM UTC
            id='growth_activities',
            timezone=pytz.utc
        )
        
        # Schedule health checks (every hour)
        self.scheduler.add_job(
            self.health_check,
            'interval',
            hours=1,
            id='health_check',
            timezone=pytz.utc
        )
        
        # Initial run
        self.health_check()
        self.find_and_process_content()
        
        # Start scheduler
        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            logger.info("🛑 Agent stopped by user")

if __name__ == "__main__":
    agent = ReliableTwitterAgent()
    agent.start()