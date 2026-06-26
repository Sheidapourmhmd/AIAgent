from google import genai
from google.genai import types
from config import GEMINI_API_KEY, GEMINI_MODEL

# ساخت کلاینت
client = genai.Client(api_key=GEMINI_API_KEY)

def process_and_summarize(content_list, topic):
    """خلاصه‌سازی و استخراج نکات کلیدی"""
    
    combined_content = "\n\n---\n\n".join(content_list[:3])  # فقط 3 منبع اول
    
    prompt = f"""
تو یک متخصص آمار و تحلیل داده هستی. محتوای زیر رو که درباره "{topic}" جمع‌آوری شده، خلاصه کن و نکات کاربردی برای دانشجو و محقق ایرانی استخراج کن.

محتوا:
{combined_content[:8000]}

خروجی:
- خلاصه کلی (2-3 پاراگراف)
- نکات کلیدی و کاربردی (5-7 مورد)
- مثال عملی اگه ممکنه
"""
    
    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )
        return response.text
    except Exception as e:
        print(f"خطا در پردازش: {e}")
        return "خطا در پردازش محتوا"
