from poster import TwitterPoster
from processor import ContentProcessor

class GrowthEngine:
    def __init__(self):
        self.poster = TwitterPoster()
        self.processor = ContentProcessor()
    
    def optimize_posting_times(self):
        # Common optimal times for engagement
        return ["09:00", "13:00", "18:00"]
    
    def engage_with_trending_topics(self):
        try:
            # Get trending topics (simplified)
            trending = ["#AIRevolution", "#Web3Development", "#BlockchainInnovation"]
            
            for topic in trending[:3]:  # Top 3 trending topics
                # Search for tweets about the topic
                tweets = self.poster.client.search_recent_tweets(  # Fixed: use self.poster.client
                    query=topic,
                    max_results=10,
                    tweet_fields=["public_metrics"]
                )
                
                # Reply to the most engaging tweets
                if tweets.data:
                    for tweet in sorted(tweets.data, 
                                       key=lambda t: t.public_metrics.get('retweet_count', 0), 
                                       reverse=True)[:2]:
                        comment = self.processor.generate_engagement_comment(tweet.text)
                        self.poster.client.create_tweet(  # Fixed: use self.poster.client
                            text=comment,
                            in_reply_to_tweet_id=tweet.id
                        )
        except Exception as e:
            print(f"Error engaging with trending topics: {e}")
    
    def run_growth_campaign(self):
        # Follow target accounts
        self.poster.follow_target_accounts()
        
        # Engage with influencers
        self.poster.engage_with_influencers()
        
        # Engage with trending topics
        self.engage_with_trending_topics()