from modules.search_engine import google_search, fetch_content
from modules.content_processor import process_and_summarize
from modules.seo_generator import generate_seo_article
from modules.word_exporter import export_to_word

def main():
    print(" ایجنت SEO شروع به کار کرد...")
    
    # موضوع مورد نظر
    topic = input("موضوع مورد نظر رو وارد کن (مثلاً: آموزش رگرسیون خطی در R): ")
    
    print(f"\n جستجو برای: {topic}")
    urls = google_search(f"{topic} آموزش فارسی", num_results=5)
    
    if not urls:
        print(" نتیجه‌ای پیدا نشد")
        return
    
    print(f" {len(urls)} لینک پیدا شد")
    
    # دریافت محتوا
    print("\n در حال دریافت محتوا...")
    contents = []
    for i, url in enumerate(urls, 1):
        print(f"  {i}. {url}")
        content = fetch_content(url)
        if content:
            contents.append(content)
    
    if not contents:
        print("❌ محتوایی دریافت نشد")
        return
    
    # پردازش و خلاصه‌سازی
    print("\n پردازش محتوا...")
    summary = process_and_summarize(contents, topic)
    print(f"\n خلاصه:\n{summary[:500]}...\n")
    
    # تولید مقاله سئو شده
    print(" تولید مقاله...")
    article = generate_seo_article(summary, topic)
    
    # ذخیره در Word
    print("\n ذخیره در Word...")
    export_to_word(article, topic)
    
    print("\n تمام! فایل توی پوشه output ذخیره شد.")

if __name__ == "__main__":
    main()
