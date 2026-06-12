#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔄 أداة تحويل PDF العربي إلى Word - تطبيق ويب
مُحسّن للنشر على Render
"""

import streamlit as st
import os
import sys
from pathlib import Path
import time

# إضافة المسار الحالي
sys.path.insert(0, str(Path(__file__).parent))

from pdf_to_word_arabic import pdf_to_word_advanced

# ==========================================
# إعدادات الصفحة
# ==========================================

st.set_page_config(
    page_title="PDF to Word - Arabic | تحويل PDF إلى Word",
    page_icon="📄",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================
# CSS مخصص
# ==========================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap');

    .main {
        direction: rtl;
        font-family: 'Cairo', sans-serif;
    }

    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 18px;
        font-weight: 600;
        padding: 14px;
        border-radius: 10px;
        border: none;
        transition: all 0.3s ease;
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }

    .success-box {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        color: #155724;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #b1dfbb;
        margin: 15px 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }

    .info-box {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        color: #1565c0;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #90caf9;
        margin: 15px 0;
    }

    .warning-box {
        background: linear-gradient(135deg, #fff3e0 0%, #ffe0b2 100%);
        color: #e65100;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #ffcc80;
        margin: 10px 0;
    }

    h1 {
        font-family: 'Cairo', sans-serif !important;
        font-weight: 700 !important;
        text-align: center;
        color: #1a1a2e;
    }

    .subtitle {
        text-align: center;
        color: #666;
        font-size: 16px;
        margin-bottom: 30px;
    }

    .rtl-text {
        direction: rtl;
        text-align: right;
    }

    .feature-icon {
        font-size: 24px;
        margin-left: 10px;
    }

    .stProgress > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# Header
# ==========================================

st.markdown("<h1>📄 تحويل PDF العربي إلى Word</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>أداة مجانية لتحويل ملفات PDF العربية إلى Word مع الحفاظ على التنسيقات والجداول</p>", unsafe_allow_html=True)

st.markdown("---")

# ==========================================
# مميزات الأداة
# ==========================================

st.markdown("""
<div class="info-box rtl-text">
    <h4>✨ المميزات:</h4>
    <p>✅ دعم النص العربي (RTL) &nbsp;&nbsp;|&nbsp;&nbsp; 
    ✅ استخراج الجداول &nbsp;&nbsp;|&nbsp;&nbsp; 
    ✅ استخراج الصور &nbsp;&nbsp;|&nbsp;&nbsp; 
    ✅ OCR للملفات الممسوحة</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# رفع الملف
# ==========================================

st.markdown("<h3 style='text-align: right;'>📤 ارفع ملف PDF</h3>", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "",
    type=['pdf'],
    help="الحد الأقصى: 50 ميجابايت",
    label_visibility="collapsed"
)

# ==========================================
# الخيارات المتقدمة
# ==========================================

with st.expander("⚙️ الخيارات المتقدمة", expanded=False):
    col1, col2 = st.columns(2)

    with col1:
        use_ocr = st.checkbox(
            "🔍 تفعيل OCR",
            value=False,
            help="استخدم هذا إذا كان الملف ممسوحًا ضوئيًا (صور)"
        )

    with col2:
        extract_images = st.checkbox(
            "🖼️ استخراج الصور",
            value=True,
            help="استخراج الصور من PDF وإدراجها في Word"
        )

    st.markdown("""
    <div class="warning-box rtl-text">
        <strong>💡 نصيحة:</strong> إذا كان الملف نصيًا (يمكن نسخ النص منه)، لا تفعل OCR لأنه أبطأ.
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# زر التحويل
# ==========================================

st.markdown("<br>", unsafe_allow_html=True)

if uploaded_file is not None:
    # معلومات الملف
    file_size_mb = len(uploaded_file.getvalue()) / 1024 / 1024

    st.markdown(f"""
    <div class="info-box rtl-text">
        <strong>📊 معلومات الملف:</strong><br>
        • الاسم: {uploaded_file.name}<br>
        • الحجم: {file_size_mb:.2f} ميجابايت
    </div>
    """, unsafe_allow_html=True)

    # تحذير للملفات الكبيرة
    if file_size_mb > 10:
        st.warning("⚠️ الملف كبير، قد يستغرق التحويل وقتًا أطول")

    if st.button("🚀 بدء التحويل", use_container_width=True):
        # شريط التقدم
        progress_bar = st.progress(0)
        status_text = st.empty()

        try:
            # حفظ الملف
            status_text.text("⏳ جاري حفظ الملف...")
            progress_bar.progress(10)

            input_path = f"/tmp/{uploaded_file.name}"
            with open(input_path, "wb") as f:
                f.write(uploaded_file.getvalue())

            output_name = uploaded_file.name.replace('.pdf', '.docx')
            output_path = f"/tmp/{output_name}"

            # التحويل
            status_text.text("⏳ جاري التحويل... قد يستغرق بضع دقائق")
            progress_bar.progress(30)

            # محاكاة التقدم
            for i in range(30, 80, 10):
                time.sleep(0.5)
                progress_bar.progress(i)

            result = pdf_to_word_advanced(
                pdf_path=input_path,
                output_path=output_path,
                use_ocr=use_ocr,
                extract_images=extract_images
            )

            progress_bar.progress(90)
            status_text.text("⏳ جاري إعداد الملف للتنزيل...")

            if result and os.path.exists(result):
                progress_bar.progress(100)
                status_text.empty()

                # قراءة الملف
                with open(result, "rb") as f:
                    word_data = f.read()

                output_size_kb = len(word_data) / 1024

                st.markdown(f"""
                <div class="success-box rtl-text">
                    <h3>✅ تم التحويل بنجاح!</h3>
                    <p>📄 اسم الملف: <strong>{output_name}</strong><br>
                    📊 الحجم: <strong>{output_size_kb:.1f} كيلوبايت</strong><br>
                    ⬇️ اضغط على الزر أدناه للتنزيل</p>
                </div>
                """, unsafe_allow_html=True)

                # زر التنزيل
                st.download_button(
                    label="📥 تحميل ملف Word",
                    data=word_data,
                    file_name=output_name,
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    use_container_width=True
                )

                # تنظيف
                os.remove(input_path)
                os.remove(result)

            else:
                st.error("❌ فشل التحويل. يرجى المحاولة مرة أخرى.")

        except Exception as e:
            st.error(f"❌ حدث خطأ: {str(e)}")
            st.info("💡 نصيحة: جرب تعطيل OCR أو استخراج الصور إذا كان الملف كبيرًا")

else:
    st.info("👆 ارفع ملف PDF لبدء التحويل")

# ==========================================
# Footer
# ==========================================

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; font-size: 12px; padding: 20px;">
    <p>🛡️ <strong>أمان:</strong> ملفاتك تُحذف تلقائيًا بعد التحويل</p>
    <p>🔓 <strong>مجاني:</strong> بدون قيود أو علامات مائية</p>
    <p>📧 <strong>للتواصل:</strong> example@email.com</p>
</div>
""", unsafe_allow_html=True)
