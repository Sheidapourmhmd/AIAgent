from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os
from config import OUTPUT_DIR

def export_to_word(content, topic):
    """ذخیره محتوا در فایل Word"""
    
    doc = Document()
    
    # تنظیم فونت فارسی
    style = doc.styles['Normal']
    font = style.font
    font.name = 'B Nazanin'
    font.size = Pt(12)
    
    # عنوان
    title = doc.add_heading(topic, level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    
    # محتوای اصلی
    paragraphs = content.split('\n\n')
    for para in paragraphs:
        if para.strip():
            p = doc.add_paragraph(para.strip())
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    
    # ذخیره فایل
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filename = f"{OUTPUT_DIR}/{topic.replace(' ', '_')}.docx"
    doc.save(filename)
    
    print(f"✅ فایل ذخیره شد: {filename}")
    return filename
