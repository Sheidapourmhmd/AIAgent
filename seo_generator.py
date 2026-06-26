from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL

# ساخت کلاینت
client = genai.Client(api_key=GEMINI_API_KEY)

def generate_seo_article(summary, topic):
    """تولید مقاله فارسی سئو شده"""
    
    prompt = f"""
تو یک نویسنده محتوای سئو هستی. بر اساس خلاصه زیر، یک مقاله کامل فارسی بنویس:

موضوع: {topic}

خلاصه:
{summary}

مقاله باید شامل:
1. عنوان جذاب و سئو شده
2. متا دیسکریپشن (150-160 کاراکتر)
3. 5 کلمه کلیدی مرتبط
4. ساختار هدینگ (H2, H3)
5. متن اصلی (800-1200 کلمه)
6. نتیجه‌گیری

لحن: آکادمیک اما قابل فهم برای دانشجو
"""
    
    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )
        return response.text
    except Exception as e:
        print(f"خطا در تولید مقاله: {e}")
        return "خطا در تولید محتوا"
