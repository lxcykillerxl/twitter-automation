#!/usr/bin/env python3

import requests
import json
import random
from datetime import datetime, timedelta
import config

class EnhancedContentAggregator:
    """Enhanced content aggregator with additional meme sources and features"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def fetch_trending_memes_imgur(self):
        """Fetch trending memes from Imgur API"""
        memes = []
        try:
            # Imgur API endpoint for trending images
            url = "https://api.imgur.com/3/gallery/hot/viral/0.json"
            headers = {"Authorization": f"Client-ID {getattr(config, 'IMGUR_CLIENT_ID', '')}"} 
            
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                for item in data.get('data', [])[:10]:
                    if item.get('type', '').startswith('image/') and 'programming' in item.get('title', '').lower():
                        memes.append({
                            'title': item.get('title', ''),
                            'url': item.get('link', ''),
                            'permalink': f"https://imgur.com/{item.get('id', '')}",
                            'source': 'imgur',
                            'score': item.get('ups', 0)
                        })
        except Exception as e:
            print(f"Error fetching from Imgur: {e}")
        
        return memes
    
    def fetch_dev_to_articles(self):
        """Fetch trending articles from Dev.to"""
        articles = []
        try:
            url = "https://dev.to/api/articles?tag=programming&top=7"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                for article in data[:5]:
                    articles.append({
                        'title': article.get('title', ''),
                        'link': article.get('url', ''),
                        'summary': article.get('description', ''),
                        'published': article.get('published_at', ''),
                        'source': 'dev.to',
                        'tags': article.get('tag_list', [])
                    })
        except Exception as e:
            print(f"Error fetching from Dev.to: {e}")
        
        return articles
    
    def fetch_github_trending(self):
        """Fetch trending repositories from GitHub"""
        repos = []
        try:
            # GitHub trending API (unofficial)
            url = "https://api.github.com/search/repositories?q=created:>2024-01-01&sort=stars&order=desc"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                for repo in data.get('items', [])[:5]:
                    repos.append({
                        'name': repo.get('full_name', ''),
                        'description': repo.get('description', ''),
                        'url': repo.get('html_url', ''),
                        'stars': repo.get('stargazers_count', 0),
                        'language': repo.get('language', ''),
                        'source': 'github'
                    })
        except Exception as e:
            print(f"Error fetching from GitHub: {e}")
        
        return repos

class ContentScheduler:
    """Smart content scheduling based on engagement patterns"""
    
    def __init__(self):
        self.optimal_times = [
            {'hour': 9, 'minute': 0},   # 9 AM
            {'hour': 13, 'minute': 30}, # 1:30 PM  
            {'hour': 17, 'minute': 0},  # 5 PM
            {'hour': 20, 'minute': 0}   # 8 PM
        ]
    
    def get_next_optimal_time(self):
        """Get the next optimal posting time"""
        now = datetime.now()
        today_times = []
        
        for time_slot in self.optimal_times:
            post_time = now.replace(
                hour=time_slot['hour'], 
                minute=time_slot['minute'], 
                second=0, 
                microsecond=0
            )
            if post_time > now:
                today_times.append(post_time)
        
        if today_times:
            return min(today_times)
        else:
            # Return first slot tomorrow
            tomorrow = now + timedelta(days=1)
            return tomorrow.replace(
                hour=self.optimal_times[0]['hour'],
                minute=self.optimal_times[0]['minute'],
                second=0,
                microsecond=0
            )
    
    def should_post_now(self):
        """Check if current time is optimal for posting"""
        now = datetime.now()
        current_hour = now.hour
        
        # Optimal posting hours (9 AM, 1 PM, 5 PM, 8 PM)
        optimal_hours = [9, 13, 17, 20]
        
        return current_hour in optimal_hours

class EngagementAnalyzer:
    """Analyze and improve engagement patterns"""
    
    def __init__(self):
        self.engagement_data = []
    
    def log_engagement(self, tweet_id, content_type, engagement_metrics):
        """Log engagement data for analysis"""
        self.engagement_data.append({
            'tweet_id': tweet_id,
            'content_type': content_type,
            'timestamp': datetime.now(),
            'metrics': engagement_metrics
        })
    
    def get_best_performing_content_type(self):
        """Analyze which content type performs best"""
        if not self.engagement_data:
            return 'meme'  # Default to memes
        
        type_performance = {}
        for entry in self.engagement_data:
            content_type = entry['content_type']
            likes = entry['metrics'].get('likes', 0)
            retweets = entry['metrics'].get('retweets', 0)
            
            if content_type not in type_performance:
                type_performance[content_type] = []
            
            type_performance[content_type].append(likes + retweets * 2)
        
        # Calculate average performance
        avg_performance = {}
        for content_type, scores in type_performance.items():
            avg_performance[content_type] = sum(scores) / len(scores)
        
        return max(avg_performance, key=avg_performance.get)

class HashtagOptimizer:
    """Optimize hashtag usage for better reach"""
    
    def __init__(self):
        self.trending_hashtags = []
        self.last_update = None
    
    def update_trending_hashtags(self):
        """Update trending hashtags (mock implementation)"""
        # In a real implementation, you'd fetch from Twitter API
        tech_hashtags = [
            '#AI', '#MachineLearning', '#Python', '#JavaScript', 
            '#React', '#NodeJS', '#Docker', '#Kubernetes',
            '#DevOps', '#CloudComputing', '#Cybersecurity',
            '#DataScience', '#WebDevelopment', '#MobileApp'
        ]
        
        self.trending_hashtags = random.sample(tech_hashtags, 8)
        self.last_update = datetime.now()
    
    def get_optimal_hashtags(self, content_type, max_hashtags=3):
        """Get optimal hashtags for content"""
        if not self.trending_hashtags or not self.last_update or \
           (datetime.now() - self.last_update).total_seconds() > 21600:  # 6 hours in seconds
            self.update_trending_hashtags()
        
        # Base hashtags by content type
        base_hashtags = {
            'meme': ['#ProgrammerHumor', '#TechMemes', '#CodingLife'],
            'news': ['#TechNews', '#Programming', '#Development'],
            'github': ['#OpenSource', '#GitHub', '#Coding']
        }
        
        selected = base_hashtags.get(content_type, ['#Tech'])
        
        # Add trending hashtags
        available_trending = [h for h in self.trending_hashtags if h not in selected]
        selected.extend(random.sample(available_trending, 
                                    min(max_hashtags - len(selected), len(available_trending))))
        
        return selected[:max_hashtags]

# Usage example
if __name__ == "__main__":
    # Test enhanced features
    enhanced_agg = EnhancedContentAggregator()
    scheduler = ContentScheduler()
    hashtag_opt = HashtagOptimizer()
    
    print("Testing enhanced features...")
    print(f"Next optimal posting time: {scheduler.get_next_optimal_time()}")
    print(f"Should post now: {scheduler.should_post_now()}")
    print(f"Optimal hashtags for memes: {hashtag_opt.get_optimal_hashtags('meme')}")