#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
أداة تحويل PDF العربي إلى Word
مع دعم: النصوص | الجداول | الصور | OCR

المؤلف: تم بناؤه بواسطة AI
التاريخ: 2026-06-12
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from lxml import etree
from PIL import Image
import pdfplumber
import pytesseract
import cv2
import numpy as np
from pdf2image import convert_from_path
import io
import os
import sys
import argparse
import warnings
warnings.filterwarnings('ignore')

# ==========================================
# دوال مساعدة
# ==========================================

def set_rtl(paragraph):
    """جعل الفقرة من اليمين لليسار"""
    p = paragraph._element
    pPr = p.get_or_add_pPr()
    bidi = etree.SubElement(pPr, qn('w:bidi'))
    bidi.set(qn('w:bidi'), '1')

def add_rtl_text(paragraph, text, font_name='Arial', font_size=12, bold=False, color=None):
    """إضافة نص عربي مع التنسيق"""
    run = paragraph.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.rtl = True
    if color:
        run.font.color.rgb = RGBColor(*color)
    return run

def is_scanned_pdf(pdf_path):
    """التحقق إذا كان PDF ممسوحًا ضوئيًا (صور فقط)"""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages[:2]:
                text = page.extract_text()
                if text and text.strip():
                    return False
        return True
    except:
        return True

def extract_images_from_pdf(pdf_path, page_num=0):
    """استخراج الصور من صفحة PDF"""
    images = []
    try:
        pil_images = convert_from_path(
            pdf_path, 
            first_page=page_num+1, 
            last_page=page_num+1,
            dpi=200
        )
        for img in pil_images:
            img_byte_arr = io.BytesIO()
            img.save(img_byte_arr, format='PNG')
            img_byte_arr.seek(0)
            images.append(img_byte_arr)
    except Exception as e:
        print(f"  ⚠️ تعذر استخراج الصور: {e}")
    return images

def ocr_arabic_image(image_bytes):
    """تطبيق OCR على صورة عربية"""
    try:
        image = Image.open(image_bytes)
        custom_config = r'--oem 3 --psm 6 -l ara+eng'
        text = pytesseract.image_to_string(image, config=custom_config)
        return text.strip()
    except Exception as e:
        print(f"  ⚠️ خطأ في OCR: {e}")
        return ""

# ==========================================
# الدالة الرئيسية
# ==========================================

def pdf_to_word_advanced(pdf_path, output_path=None, use_ocr=False, extract_images=True):
    """
    تحويل PDF عربي إلى Word مع دعم كامل

    المعاملات:
        pdf_path: مسار ملف PDF
        output_path: مسار ملف Word (اختياري)
        use_ocr: استخدام OCR للملفات الممسوحة
        extract_images: استخراج الصور
    """

    if not os.path.exists(pdf_path):
        print(f"❌ خطأ: الملف '{pdf_path}' غير موجود!")
        return None

    if output_path is None:
        output_path = pdf_path.replace('.pdf', '.docx')

    print("=" * 60)
    print("🔄 أداة تحويل PDF العربي إلى Word")
    print("=" * 60)
    print(f"📂 ملف PDF: {pdf_path}")
    print(f"📄 ملف Word: {output_path}")
    print("-" * 60)

    # التحقق من نوع الملف
    is_scanned = is_scanned_pdf(pdf_path)
    if is_scanned:
        print("🔍 تم اكتشاف: PDF ممسوح ضوئيًا (صور)")
        if not use_ocr:
            print("⚠️ تنبيه: فعّل --ocr لاستخراج النصوص من الملف الممسوح")
    else:
        print("📄 تم اكتشاف: PDF نصي")

    print("-" * 60)

    # إنشاء مستند Word
    word_doc = Document()
    style = word_doc.styles['Normal']
    style.font.name = 'Arial'
    style.font.size = Pt(12)

    # فتح PDF
    with pdfplumber.open(pdf_path) as pdf:
        total_pages = len(pdf.pages)
        print(f"📊 عدد الصفحات: {total_pages}")
        print("=" * 60)

        for page_num, page in enumerate(pdf.pages):
            print(f"\n📄 معالجة الصفحة {page_num + 1}/{total_pages}...")

            # 1. استخراج النصوص
            text = page.extract_text()
            if text and text.strip():
                print(f"   ✏️ استخراج النصوص...")
                lines = text.split('\n')
                for line in lines:
                    line = line.strip()
                    if line:
                        para = word_doc.add_paragraph()
                        set_rtl(para)
                        para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                        add_rtl_text(para, line, font_name='Arial', font_size=12)

            # 2. OCR للملفات الممسوحة
            elif is_scanned and use_ocr:
                print(f"   🔍 تطبيق OCR...")
                pil_images = convert_from_path(
                    pdf_path, 
                    first_page=page_num+1, 
                    last_page=page_num+1,
                    dpi=300
                )
                if pil_images:
                    img_byte_arr = io.BytesIO()
                    pil_images[0].save(img_byte_arr, format='PNG')
                    img_byte_arr.seek(0)

                    ocr_text = ocr_arabic_image(img_byte_arr)
                    if ocr_text:
                        for line in ocr_text.split('\n'):
                            if line.strip():
                                para = word_doc.add_paragraph()
                                set_rtl(para)
                                para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                                add_rtl_text(para, line, font_name='Arial', font_size=12)
                        print(f"   ✅ تم استخراج النصوص بالـ OCR")

            # 3. استخراج الجداول
            tables = page.extract_tables()
            if tables:
                print(f"   📊 استخراج الجداول ({len(tables)} جدول)...")
                for table_data in tables:
                    if table_data and len(table_data) > 0:
                        max_cols = max(len(row) for row in table_data)
                        word_table = word_doc.add_table(
                            rows=len(table_data), 
                            cols=max_cols
                        )
                        word_table.style = 'Table Grid'
                        word_table.alignment = WD_ALIGN_PARAGRAPH.RIGHT

                        for i, row_data in enumerate(table_data):
                            for j in range(max_cols):
                                cell = word_table.rows[i].cells[j]
                                cell.text = str(row_data[j]) if j < len(row_data) else ""
                                for paragraph in cell.paragraphs:
                                    set_rtl(paragraph)
                                    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                                    for run in paragraph.runs:
                                        run.font.name = 'Arial'
                                        run.font.size = Pt(11)
                print(f"   ✅ تم استخراج الجداول")

            # 4. استخراج الصور
            if extract_images:
                print(f"   🖼️ استخراج الصور...")
                images = extract_images_from_pdf(pdf_path, page_num)
                if images:
                    for img_bytes in images:
                        try:
                            word_doc.add_picture(img_bytes, width=Inches(5))
                            print(f"   ✅ تم إضافة صورة")
                        except Exception as e:
                            print(f"   ⚠️ تعذر إضافة صورة: {e}")
                else:
                    print(f"   ℹ️ لا توجد صور في هذه الصفحة")

            # فاصل بين الصفحات
            if page_num < total_pages - 1:
                word_doc.add_page_break()

    # حفظ الملف
    word_doc.save(output_path)
    print("\n" + "=" * 60)
    print(f"✅ تم التحويل بنجاح!")
    print(f"📄 ملف Word: {output_path}")
    print(f"📊 الحجم: {os.path.getsize(output_path) / 1024:.1f} كيلوبايت")
    print("=" * 60)

    return output_path

# ==========================================
# نقطة الدخول الرئيسية
# ==========================================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="أداة تحويل PDF العربي إلى Word",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
أمثلة الاستخدام:
  python pdf_to_word.py input.pdf
  python pdf_to_word.py input.pdf -o output.docx
  python pdf_to_word.py input.pdf --ocr
  python pdf_to_word.py input.pdf --no-images
        """
    )

    parser.add_argument("input", help="مسار ملف PDF المدخل")
    parser.add_argument("-o", "--output", help="مسار ملف Word الناتج (اختياري)")
    parser.add_argument("--ocr", action="store_true", help="تفعيل OCR للملفات الممسوحة")
    parser.add_argument("--no-images", action="store_true", help="عدم استخراج الصور")

    args = parser.parse_args()

    pdf_to_word_advanced(
        pdf_path=args.input,
        output_path=args.output,
        use_ocr=args.ocr,
        extract_images=not args.no_images
    )
