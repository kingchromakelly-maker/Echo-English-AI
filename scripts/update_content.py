import json
import requests
from bs4 import BeautifulSoup
from datetime import date

def fetch_ted_music():
    """ 模拟抓取 TED 音乐相关内容 (未来可以通过真实 API 增强) """
    return {
        "title": "The Evolution of British Sound in TED Talks",
        "video_url": "https://www.youtube.com/embed/dQw4w9WgXcQ", # 这里可以动态抓取
        "sentences": [
            {"en": "British music defines a generation's identity.", "zh": "英国音乐定义了一代人的身份。"},
            {"en": "Exploring the sonic landscape of London's past.", "zh": "探索伦敦过去的音景。"}
        ]
    }

def fetch_ielts_reading():
    """ 模拟抓取雅思学术文章 (例如从 British Council 官网获取) """
    return {
        "title": "IELTS Academic: The Impact of Artificial Intelligence",
        "sentences": [
            {"en": "AI is transforming the modern job market.", "zh": "人工智能正在改变现代就业市场。"},
            {"en": "Ethics play a vital role in data development.", "zh": "道德在数据开发中起着至关重要的作用。"}
        ]
    }

def fetch_lifestyle_daily():
    """ 模拟生成欧美生活/健康类内容 """
    return {
        "title": "Top 5 Morning Habits for Productivity",
        "sentences": [
            {"en": "Starting your day with a light exercise boosts focus.", "zh": "早起简单的锻炼可以增强注意力。"},
            {"en": "Proper hydration improves physical performance.", "zh": "适当的水分摄入能提高身体机能。"}
        ]
    }

def update_all_content():
    new_data = {
        "last_updated": str(date.today()),
        "ted_music": fetch_ted_music(),
        "ielts": fetch_ielts_reading(),
        "lifestyle": fetch_lifestyle_daily()
    }
    
    with open('data/content.json', 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)
    
    print("Content successfully updated on", date.today())

if __name__ == "__main__":
    update_all_content()
