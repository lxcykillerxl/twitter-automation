# 🚀 Deployment Guide

## Quick Start

### 1. Clone and Setup
```bash
git clone https://github.com/yourusername/twitter-agent.git
cd twitter-agent
python setup.py
```

### 2. Configure APIs
Edit `config.py` with your API credentials:
- Twitter API keys
- Reddit credentials  
- Telegram bot token
- Gemini API key

### 3. Test Setup
```bash
python test_memes.py
python test_poster.py
```

### 4. Run Agent
```bash
# Recommended for production
python reliable_agent.py

# Or with enhanced features
python improved_agent.py
```

## Production Deployment

### Using systemd (Linux)

1. Create service file:
```bash
sudo nano /etc/systemd/system/twitter-agent.service
```

2. Add configuration:
```ini
[Unit]
Description=Twitter Agent
After=network.target

[Service]
Type=simple
User=your-username
WorkingDirectory=/path/to/twitter-agent
ExecStart=/usr/bin/python3 reliable_agent.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

3. Enable and start:
```bash
sudo systemctl enable twitter-agent
sudo systemctl start twitter-agent
sudo systemctl status twitter-agent
```

### Using Docker

1. Create Dockerfile:
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "reliable_agent.py"]
```

2. Build and run:
```bash
docker build -t twitter-agent .
docker run -d --name twitter-agent twitter-agent
```

### Using PM2 (Node.js Process Manager)

```bash
npm install -g pm2
pm2 start reliable_agent.py --interpreter python3 --name twitter-agent
pm2 startup
pm2 save
```

## Cloud Deployment

### Heroku
1. Add `Procfile`:
```
worker: python reliable_agent.py
```

2. Deploy:
```bash
heroku create your-app-name
git push heroku main
heroku ps:scale worker=1
```

### AWS EC2
1. Launch EC2 instance
2. Install Python and dependencies
3. Clone repository
4. Configure as systemd service
5. Set up CloudWatch for monitoring

### DigitalOcean Droplet
1. Create Ubuntu droplet
2. Follow Linux deployment steps
3. Configure firewall if needed

## Monitoring

### Logs
```bash
# View logs
tail -f /var/log/twitter-agent.log

# With systemd
journalctl -u twitter-agent -f
```

### Health Checks
The agent includes built-in health monitoring that logs:
- API connection status
- Daily post counts
- Pending approvals
- Error rates

## Security Considerations

### Environment Variables
Instead of `config.py`, use environment variables:

```python
import os

TWITTER_API_KEY = os.getenv('TWITTER_API_KEY')
TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET')
# ... etc
```

### Firewall Rules
```bash
# Allow only necessary ports
sudo ufw allow ssh
sudo ufw enable
```

### Regular Updates
```bash
# Update dependencies
pip install -r requirements.txt --upgrade

# Update code
git pull origin main
sudo systemctl restart twitter-agent
```

## Troubleshooting

### Common Issues

#### Service Won't Start
```bash
# Check logs
sudo journalctl -u twitter-agent -n 50

# Check file permissions
ls -la /path/to/twitter-agent/
```

#### API Rate Limits
- Monitor API usage in logs
- Adjust posting frequency if needed
- Consider upgrading API plans

#### Memory Issues
```bash
# Monitor memory usage
htop
free -h

# Restart service if needed
sudo systemctl restart twitter-agent
```

## Performance Optimization

### Resource Usage
- CPU: Low (mostly I/O bound)
- Memory: ~50-100MB
- Network: Moderate (API calls)

### Scaling
- Run multiple instances for different accounts
- Use load balancer for high availability
- Implement database for analytics

## Backup Strategy

### Configuration
```bash
# Backup config
cp config.py config.backup.py

# Version control sensitive configs separately
```

### Data
```bash
# Backup logs and data
tar -czf backup-$(date +%Y%m%d).tar.gz logs/ data/
```

## Maintenance

### Regular Tasks
- Monitor API quotas
- Review posted content quality
- Update dependencies monthly
- Check error logs weekly

### Updates
```bash
# Safe update process
git stash
git pull origin main
pip install -r requirements.txt --upgrade
git stash pop
sudo systemctl restart twitter-agent
```