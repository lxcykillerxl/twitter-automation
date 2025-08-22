import tweepy
import config
import requests
import io
from datetime import datetime, timedelta
from processor import ContentProcessor

class TwitterPoster:
    def __init__(self):
        auth = tweepy.OAuth1UserHandler(
            config.TWITTER_API_KEY,
            config.TWITTER_API_SECRET,
            config.TWITTER_ACCESS_TOKEN,
            config.TWITTER_ACCESS_TOKEN_SECRET
        )
        self.client = tweepy.Client(
            bearer_token=config.TWITTER_BEARER_TOKEN,
            consumer_key=config.TWITTER_API_KEY,
            consumer_secret=config.TWITTER_API_SECRET,
            access_token=config.TWITTER_ACCESS_TOKEN,
            access_token_secret=config.TWITTER_ACCESS_TOKEN_SECRET
        )
        self.api = tweepy.API(auth)
        self.processor = ContentProcessor()
        self.daily_follows = 0
        self.daily_engagements = 0
        self.last_reset = datetime.now()
    
    def post_tweet(self, content):
        """Post a tweet to Twitter"""
        try:
            if 'image_url' in content:
                # Download image
                response = requests.get(content['image_url'])
                image_data = io.BytesIO(response.content)
                
                # Upload image
                media = self.api.media_upload(filename="meme.jpg", file=image_data)
                
                # Post tweet with image
                response = self.client.create_tweet(
                    text=content['text'],
                    media_ids=[media.media_id]
                )
            else:
                # Post text-only tweet
                response = self.client.create_tweet(text=content['text'])
            
            return response.data['id']
        except Exception as e:
            print(f"Error posting tweet: {e}")
            return None
    
    def engage_with_influencers(self):
        # Reset daily counters if needed
        now = datetime.now()
        if (now - self.last_reset).days >= 1:
            self.daily_follows = 0
            self.daily_engagements = 0
            self.last_reset = now
        
        if self.daily_engagements >= config.MAX_ENGAGEMENT_PER_DAY:
            return
        
        # Find tech influencers
        try:
            influencers = self.client.search_users(
                query="blockchain developer OR tech recruiter",
                user_fields=["public_metrics"]
            )
            
            for user in influencers.data[:5]:  # Engage with top 5
                # Get their recent tweets
                tweets = self.client.get_users_tweets(
                    id=user.id,
                    max_results=3,
                    tweet_fields=["public_metrics"]
                )
                
                # Reply to their most engaging tweet
                if tweets.data:
                    top_tweet = max(tweets.data, key=lambda t: t.public_metrics.get('retweet_count', 0))
                    comment = self.processor.generate_engagement_comment(top_tweet.text)
                    self.client.create_tweet(
                        text=comment,
                        in_reply_to_tweet_id=top_tweet.id
                    )
                    self.daily_engagements += 1
        except Exception as e:
            print(f"Error engaging with influencers: {e}")
    
    def follow_target_accounts(self):
        # Reset daily counters if needed
        now = datetime.now()
        if (now - self.last_reset).days >= 1:
            self.daily_follows = 0
            self.daily_engagements = 0
            self.last_reset = now
        
        if self.daily_follows >= config.MAX_FOLLOW_PER_DAY:
            return
        
        # Follow accounts that follow tech influencers
        try:
            influencers = self.client.search_users(
                query="blockchain OR web3 OR tech recruiter",
                user_fields=["public_metrics"]
            )
            
            for user in influencers.data[:3]:  # Top 3 influencers
                followers = self.client.get_users_followers(
                    id=user.id,
                    max_results=20,
                    user_fields=["description"]
                )
                
                for follower in followers.data:
                    # Check if follower has relevant keywords in bio
                    if any(keyword in follower.description.lower() for keyword in 
                          config.TARGET_ACCOUNTS):
                        self.client.follow_user(follower.id)
                        self.daily_follows += 1
                        
                        if self.daily_follows >= config.MAX_FOLLOW_PER_DAY:
                            return
        except Exception as e:
            print(f"Error following target accounts: {e}")