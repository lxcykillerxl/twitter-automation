import random
import logging
import pytz
from apscheduler.schedulers.blocking import BlockingScheduler
from aggregator import ContentAggregator
from processor import ContentProcessor
from telegram_approver import TelegramApprover
from poster import TwitterPoster
from growth import GrowthEngine

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TwitterAgent:
    def __init__(self):
        self.aggregator = ContentAggregator()
        self.processor = ContentProcessor()
        self.approver = TelegramApprover()
        self.poster = TwitterPoster()
        self.growth_engine = GrowthEngine()
        # Set timezone explicitly to avoid the error
        self.scheduler = BlockingScheduler(timezone=pytz.utc)
        self.pending_approvals = {}
    
    def find_and_process_content(self):
        logger.info("Searching for new content...")
        
        # Fetch news and memes
        news_articles = self.aggregator.fetch_news()
        memes = self.aggregator.fetch_memes()
        
        # Process content
        processed_content = []
        
        # Process news articles
        for article in random.sample(news_articles, min(2, len(news_articles))):
            tweet_text = self.processor.generate_tweet(article)
            processed_content.append({
                "type": "news",
                "text": tweet_text,
                "source": article
            })
        
        # Process memes
        for meme in random.sample(memes, min(1, len(memes))):
            meme_tweet = self.processor.generate_meme_tweet(meme)
            processed_content.append({
                "type": "meme",
                "text": meme_tweet["text"],
                "image_url": meme_tweet["image_url"],
                "source": meme
            })
        
        # Send for approval
        for content in processed_content:
            content_id = self.approver.send_for_approval(content)
            if content_id:
                self.pending_approvals[content_id] = content
                logger.info(f"Sent content for approval (ID: {content_id})")
    
    def check_approvals(self):
        logger.info("Checking for approvals...")
        try:
            result = self.approver.check_updates()
            if result:
                status = result.get("status")
                content = result.get("content")
                
                if status == "approved":
                    tweet_id = self.poster.post_tweet(content)
                    if tweet_id:
                        logger.info(f"Posted tweet (ID: {tweet_id})")
                    else:
                        logger.error("Failed to post tweet")
                    
                    # Remove from pending approvals
                    content_id = result.get("content_id")
                    if content_id in self.pending_approvals:
                        del self.pending_approvals[content_id]
                
                elif status == "rejected":
                    logger.info(f"Rejected tweet: {content['text'][:50]}...")
                    
                    # Remove from pending approvals
                    content_id = result.get("content_id")
                    if content_id in self.pending_approvals:
                        del self.pending_approvals[content_id]
                
                elif status == "edited":
                    logger.info(f"Edited tweet: {content['text'][:50]}...")
                    
                    # Keep in pending approvals for final approval
                    content_id = result.get("content_id")
                    if content_id in self.pending_approvals:
                        self.pending_approvals[content_id] = content
        except Exception as e:
            logger.error(f"Error checking approvals: {e}")
    
    def run_growth_activities(self):
        logger.info("Running growth activities...")
        try:
            self.growth_engine.run_growth_campaign()
        except Exception as e:
            logger.error(f"Error running growth activities: {e}")
    
    def start(self):
        logger.info("Starting Twitter Agent...")
        
        # Schedule content discovery (every 4 hours)
        self.scheduler.add_job(
            self.find_and_process_content,
            'interval',
            hours=4,
            id='content_discovery',
            timezone=pytz.utc  # Explicitly set timezone
        )
        
        # Schedule approval checks (every 5 minutes)
        self.scheduler.add_job(
            self.check_approvals,
            'interval',
            minutes=5,
            id='approval_checks',
            timezone=pytz.utc  # Explicitly set timezone
        )
        
        # Schedule growth activities (daily at 10 AM UTC)
        self.scheduler.add_job(
            self.run_growth_activities,
            'cron',
            hour=10,
            id='growth_activities',
            timezone=pytz.utc  # Explicitly set timezone
        )
        
        # Initial run
        self.find_and_process_content()
        
        # Start scheduler
        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            pass

if __name__ == "__main__":
    agent = TwitterAgent()
    agent.start()