# modules/search_engine.py
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

def google_search(query, num_results=5):
    """جستجو در گوگل با استفاده از scraping مستقیم"""
    try:
        print(f"🔍 در حال جستجو برای: {query}")
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        
        # جستجو در گوگل
        search_url = f"https://www.google.com/search?q={quote_plus(query)}&hl=fa&num={num_results}"
        response = requests.get(search_url, headers=headers, timeout=10)
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # استخراج لینک‌ها
        links = []
        for link in soup.find_all('a'):
            url = link.get('href')
            if url and url.startswith('/url?q='):
                actual_url = url.split('/url?q=')[1].split('&')[0]
                if actual_url.startswith('http') and len(links) < num_results:
                    links.append(actual_url)
                    print(f"  ✓ {actual_url[:80]}...")
        
        if not links:
            print("⚠️  لینکی پیدا نشد، از منابع پیش‌فرض استفاده می‌شود")
            # منابع پیش‌فرض فارسی
            links = [
                "https://fa.wikipedia.org/wiki/مدل_معادلات_ساختاری",
                "https://www.researchgate.net/topics/structural-equation-modeling"
            ]
        
        return links
        
    except Exception as e:
        print(f"❌ خطا در جستجو: {str(e)}")
        return []

def fetch_content(url, max_length=5000):
    """دریافت محتوای یک صفحه وب"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'utf-8'
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # حذف تگ‌های غیرضروری
        for tag in soup(['script', 'style', 'nav', 'footer', 'header']):
            tag.decompose()
        
        # استخراج پاراگراف‌ها
        paragraphs = soup.find_all(['p', 'article', 'section'])
        text = ' '.join([p.get_text(strip=True) for p in paragraphs])
        
        # محدود کردن طول متن
        return text[:max_length] if text else soup.get_text(separator=' ', strip=True)[:max_length]
        
    except Exception as e:
        print(f"❌ خطا در دریافت محتوا از {url}: {str(e)}")
        return ""
