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
from enhanced_features import EnhancedContentAggregator, ContentScheduler, HashtagOptimizer

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ImprovedTwitterAgent:
    def __init__(self):
        self.aggregator = ContentAggregator()
        self.enhanced_aggregator = EnhancedContentAggregator()
        self.processor = ContentProcessor()
        self.approver = TelegramApprover()
        self.poster = TwitterPoster()
        self.growth_engine = GrowthEngine()
        self.scheduler_helper = ContentScheduler()
        self.hashtag_optimizer = HashtagOptimizer()
        
        # Set timezone explicitly
        self.scheduler = BlockingScheduler(timezone=pytz.utc)
        self.pending_approvals = {}
        self.daily_post_count = 0
        self.last_reset = datetime.now()
        self.max_daily_posts = 8  # Limit posts per day
        
    def reset_daily_counters(self):
        """Reset daily counters if needed"""
        now = datetime.now()
        if (now - self.last_reset).total_seconds() >= 86400:  # 24 hours in seconds
            self.daily_post_count = 0
            self.last_reset = now
            logger.info("Daily counters reset")
    
    def find_and_process_content(self):
        """Enhanced content discovery with multiple sources"""
        logger.info("Searching for new content...")
        
        self.reset_daily_counters()
        
        if self.daily_post_count >= self.max_daily_posts:
            logger.info("Daily post limit reached, skipping content discovery")
            return
        
        try:
            # Fetch from multiple sources
            news_articles = self.aggregator.fetch_news()
            memes = self.aggregator.fetch_memes()
            
            # Enhanced sources
            dev_articles = self.enhanced_aggregator.fetch_dev_to_articles()
            github_repos = self.enhanced_aggregator.fetch_github_trending()
            
            processed_content = []
            
            # Process news articles (limit to 1-2)
            if news_articles:
                for article in random.sample(news_articles, min(2, len(news_articles))):
                    try:
                        tweet_text = self.processor.generate_tweet(article)
                        processed_content.append({
                            "type": "news",
                            "text": tweet_text,
                            "source": article,
                            "hashtags": self.hashtag_optimizer.get_optimal_hashtags('news')
                        })
                    except Exception as e:
                        logger.error(f"Error processing news article: {e}")
            
            # Process memes (limit to 1-2)
            if memes:
                for meme in random.sample(memes, min(2, len(memes))):
                    try:
                        meme_tweet = self.processor.generate_meme_tweet(meme)
                        processed_content.append({
                            "type": "meme",
                            "text": meme_tweet["text"],
                            "image_url": meme_tweet["image_url"],
                            "source": meme,
                            "hashtags": self.hashtag_optimizer.get_optimal_hashtags('meme')
                        })
                    except Exception as e:
                        logger.error(f"Error processing meme: {e}")
            
            # Process GitHub repos (limit to 1)
            if github_repos:
                repo = random.choice(github_repos)
                try:
                    repo_tweet = self.generate_github_tweet(repo)
                    processed_content.append({
                        "type": "github",
                        "text": repo_tweet,
                        "source": repo,
                        "hashtags": self.hashtag_optimizer.get_optimal_hashtags('github')
                    })
                except Exception as e:
                    logger.error(f"Error processing GitHub repo: {e}")
            
            # Send for approval
            for content in processed_content:
                try:
                    content_id = self.approver.send_for_approval(content)
                    if content_id:
                        self.pending_approvals[content_id] = content
                        logger.info(f"Sent {content['type']} content for approval (ID: {content_id})")
                except Exception as e:
                    logger.error(f"Error sending content for approval: {e}")
                    
        except Exception as e:
            logger.error(f"Error in content discovery: {e}")
    
    def generate_github_tweet(self, repo):
        """Generate tweet for GitHub repository"""
        templates = [
            "🔥 Trending on GitHub: {name}\n{description}\n⭐ {stars} stars\n{url}",
            "Check out this {language} project: {name}\n{description}\n{url} ⭐{stars}",
            "Open source gem: {name}\n{description}\n{stars}⭐ {url}"
        ]
        
        template = random.choice(templates)
        tweet = template.format(
            name=repo['name'],
            description=repo['description'][:100] + "..." if len(repo['description']) > 100 else repo['description'],
            stars=repo['stars'],
            language=repo['language'] or 'Code',
            url=repo['url']
        )
        
        # Ensure under 280 characters
        if len(tweet) > 250:  # Leave room for hashtags
            tweet = f"🔥 {repo['name']}\n{repo['description'][:80]}...\n{repo['url']}"
        
        return tweet
    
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
                    # Add optimized hashtags to content
                    if 'hashtags' in content:
                        hashtag_str = " ".join(content['hashtags'])
                        if len(content['text'] + " " + hashtag_str) <= 280:
                            content['text'] += " " + hashtag_str
                    
                    tweet_id = self.poster.post_tweet(content)
                    if tweet_id:
                        self.daily_post_count += 1
                        logger.info(f"Posted {content.get('type', 'unknown')} tweet (ID: {tweet_id})")
                    else:
                        logger.error("Failed to post tweet")
                    
                    # Remove from pending approvals
                    if content_id in self.pending_approvals:
                        del self.pending_approvals[content_id]
                
                elif status == "rejected":
                    logger.info(f"Rejected {content.get('type', 'unknown')} tweet")
                    if content_id in self.pending_approvals:
                        del self.pending_approvals[content_id]
                
                elif status == "edited":
                    logger.info(f"Edited {content.get('type', 'unknown')} tweet")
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
        logger.info("Performing health check...")
        
        try:
            # Check Reddit API
            if self.aggregator.reddit:
                logger.info("✅ Reddit API: Connected")
            else:
                logger.warning("❌ Reddit API: Disconnected")
            
            # Check pending approvals count
            pending_count = len(self.pending_approvals)
            logger.info(f"📋 Pending approvals: {pending_count}")
            
            # Check daily post count
            logger.info(f"📊 Daily posts: {self.daily_post_count}/{self.max_daily_posts}")
            
            # Check if it's optimal posting time
            if self.scheduler_helper.should_post_now():
                logger.info("⏰ Current time is optimal for posting")
            else:
                next_time = self.scheduler_helper.get_next_optimal_time()
                logger.info(f"⏰ Next optimal posting time: {next_time}")
                
        except Exception as e:
            logger.error(f"Error in health check: {e}")
    
    def start(self):
        logger.info("Starting Improved Twitter Agent...")
        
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
            logger.info("Agent stopped by user")

if __name__ == "__main__":
    agent = ImprovedTwitterAgent()
    agent.start()