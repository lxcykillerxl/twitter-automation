import requests
import config
import time
import json
import uuid

class TelegramApprover:
    def __init__(self):
        self.base_url = f"https://api.telegram.org/bot{config.TELEGRAM_BOT_TOKEN}"
        self.pending_approvals = {}
    
    def send_for_approval(self, content):
        content_id = str(uuid.uuid4())
        self.pending_approvals[content_id] = content
        
        message_text = f"📝 *New Tweet for Approval*\n\n{content['text']}\n\n"
        
        if 'image_url' in content:
            message_text += f"🖼️ [View Image]({content['image_url']})\n\n"
        
        message_text += "Please choose an action:"
        
        # Create inline keyboard
        keyboard = {
            "inline_keyboard": [
                [
                    {"text": "✅ Approve", "callback_data": f"approve_{content_id}"},
                    {"text": "❌ Reject", "callback_data": f"reject_{content_id}"}
                ],
                [
                    {"text": "✏️ Edit", "callback_data": f"edit_{content_id}"}
                ]
            ]
        }
        
        payload = {
            "chat_id": config.TELEGRAM_CHAT_ID,
            "text": message_text,
            "parse_mode": "Markdown",
            "reply_markup": json.dumps(keyboard)
        }
        
        try:
            response = requests.post(f"{self.base_url}/sendMessage", json=payload)
            return content_id
        except Exception as e:
            print(f"Error sending approval request: {e}")
            return None
    
    def check_updates(self):
        try:
            # Get updates
            response = requests.get(f"{self.base_url}/getUpdates")
            updates = response.json().get("result", [])
            
            for update in updates:
                if "callback_query" in update:
                    callback_query = update["callback_query"]
                    callback_data = callback_query["data"]
                    callback_id = callback_query["id"]
                    
                    # Extract action and content_id
                    parts = callback_data.split("_", 1)
                    action = parts[0]
                    content_id = parts[1] if len(parts) > 1 else None
                    
                    if content_id in self.pending_approvals:
                        content = self.pending_approvals[content_id]
                        
                        # Acknowledge the callback
                        requests.post(f"{self.base_url}/answerCallbackQuery", 
                                    json={"callback_query_id": callback_id})
                        
                        # Send confirmation message
                        if action == "approve":
                            self._send_message(f"✅ Tweet approved: {content['text'][:50]}...")
                            return {"status": "approved", "content": content}
                        elif action == "reject":
                            self._send_message(f"❌ Tweet rejected: {content['text'][:50]}...")
                            del self.pending_approvals[content_id]
                            return {"status": "rejected", "content": content}
                        elif action == "edit":
                            self._send_message(f"✏️ Please send the edited tweet text for: {content['text'][:50]}...")
                            return {"status": "edit", "content": content, "content_id": content_id}
                
                # Handle text messages (for edit responses)
                if "message" in update and "text" in update["message"]:
                    message = update["message"]
                    if message["chat"]["id"] == int(config.TELEGRAM_CHAT_ID):
                        text = message["text"]
                        # Check if this is an edit response
                        if text.startswith("/edit "):
                            parts = text.split(" ", 2)
                            if len(parts) >= 2:
                                content_id = parts[1]
                                if content_id in self.pending_approvals:
                                    edited_text = parts[2] if len(parts) > 2 else ""
                                    content = self.pending_approvals[content_id]
                                    content["text"] = edited_text
                                    self._send_message(f"✏️ Tweet updated: {edited_text[:50]}...")
                                    return {"status": "edited", "content": content}
            
            return None
        except Exception as e:
            print(f"Error checking updates: {e}")
            return None
    
    def _send_message(self, text):
        payload = {
            "chat_id": config.TELEGRAM_CHAT_ID,
            "text": text,
            "parse_mode": "Markdown"
        }
        try:
            requests.post(f"{self.base_url}/sendMessage", json=payload)
        except Exception as e:
            print(f"Error sending message: {e}")