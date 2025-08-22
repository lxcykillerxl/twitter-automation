import google.generativeai as genai
import config
import json

class ContentProcessor:
    def __init__(self):
        genai.configure(api_key=config.GEMINI_API_KEY)
        # Make sure you're using the correct model name
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def generate_tweet(self, article):
        prompt = f"""
        Create an engaging tweet about this tech news article:
        
        Title: {article['title']}
        Summary: {article['summary']}
        Link: {article['link']}
        
        Requirements:
        - Must be under 280 characters
        - Include 2-3 relevant hashtags from {config.TARGET_HASHTAGS}
        - Make it insightful and professional to attract tech recruiters
        - End with a question to encourage engagement
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            print(f"Error generating tweet: {e}")
            return self._generate_fallback_news_tweet(article)
    
    def _generate_fallback_news_tweet(self, article):
        """Generate a news tweet without AI when API is unavailable"""
        import random
        
        # Template-based tweet generation
        templates = [
            "Breaking: {title} {hashtags}",
            "Tech Update: {title} {hashtags}",
            "Industry News: {title} {hashtags}",
            "📰 {title} - What are your thoughts? {hashtags}",
            "🔥 Hot off the press: {title} {hashtags}",
            "💡 Interesting read: {title} {hashtags}"
        ]
        
        # Select random hashtags
        hashtags = random.sample(config.TARGET_HASHTAGS, 2)
        hashtag_str = " ".join(hashtags)
        
        # Select random template
        template = random.choice(templates)
        
        # Truncate title if needed
        title = article['title']
        max_title_length = 280 - len(template) - len(hashtag_str) - len(article['link']) - 10
        if len(title) > max_title_length:
            title = title[:max_title_length-3] + "..."
        
        tweet_text = template.format(title=title, hashtags=hashtag_str)
        
        # Add link if there's space
        if len(tweet_text) + len(article['link']) + 1 <= 280:
            tweet_text += f" {article['link']}"
        
        return tweet_text
    
    def generate_meme_tweet(self, meme):
        prompt = f"""
        Create a witty tweet for this tech meme:
        
        Meme Title: {meme['title']}
        Source: {meme['permalink']}
        
        Requirements:
        - Must be under 280 characters
        - Include 1-2 relevant hashtags from {config.TARGET_HASHTAGS}
        - Make it humorous but professional to show personality to recruiters
        """
        
        try:
            response = self.model.generate_content(prompt)
            return {
                "text": response.text.strip(),
                "image_url": meme['url']
            }
        except Exception as e:
            print(f"Error generating meme tweet: {e}")
            # Fallback to template-based tweet generation
            return self._generate_fallback_meme_tweet(meme)
    
    def _generate_fallback_meme_tweet(self, meme):
        """Generate a meme tweet without AI when API is unavailable"""
        import random
        
        # Template-based tweet generation
        templates = [
            "When you see this meme and relate too hard 😅 {hashtags}",
            "Programming life in a nutshell 💻 {hashtags}",
            "Every developer right now: {hashtags}",
            "This hits different when you're debugging at 2 AM 🌙 {hashtags}",
            "Tag a developer who needs to see this 👨‍💻 {hashtags}",
            "The accuracy is painful 😂 {hashtags}"
        ]
        
        # Select random hashtags
        hashtags = random.sample(config.TARGET_HASHTAGS, 2)
        hashtag_str = " ".join(hashtags)
        
        # Select random template
        template = random.choice(templates)
        tweet_text = template.format(hashtags=hashtag_str)
        
        # Ensure it's under 280 characters
        if len(tweet_text) > 280:
            tweet_text = f"Programming humor at its finest 💻 {hashtag_str}"
        
        return {
            "text": tweet_text,
            "image_url": meme['url']
        }
    
    def generate_engagement_comment(self, tweet):
        prompt = f"""
        Create a thoughtful reply to this tweet:
        
        Tweet: {tweet}
        
        Requirements:
        - Must be under 280 characters
        - Add value to the conversation
        - Showcase your expertise in blockchain/tech
        - Be professional but friendly
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            print(f"Error generating comment: {e}")
            return "Interesting perspective! Thanks for sharing."