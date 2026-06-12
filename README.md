# 🔄 أداة تحويل PDF العربي إلى Word

أداة مجانية ومفتوحة المصدر لتحويل ملفات PDF العربية إلى Word مع الحفاظ على التنسيقات والجداول والصور.

## ✨ المميزات

- ✅ **النصوص العربية**: دعم كامل للاتجاه من اليمين لليسار (RTL)
- ✅ **الجداول**: استخراج وحفظ هيكل الجداول
- ✅ **الصور**: استخراج وإدراج الصور في ملف Word
- ✅ **OCR**: دعم الملفات الممسوحة ضوئيًا (صور)
- ✅ **مجانية**: بدون قيود أو علامات مائية
- 🔒 **آمنة**: ملفاتك تُحذف تلقائيًا بعد التحويل

## 🚀 طريقة الاستخدام

### 1. تطبيق الويب (الأسهل)

```bash
# تثبيت المتطلبات
pip install -r requirements.txt

# تشغيل التطبيق
streamlit run app.py
```

ثم افتح المتصفح على: `http://localhost:8501`

### 2. سطر الأوامر

```bash
# تحويل أساسي
python pdf_to_word_arabic.py input.pdf

# مع OCR للملفات الممسوحة
python pdf_to_word_arabic.py input.pdf --ocr

# بدون استخراج الصور
python pdf_to_word_arabic.py input.pdf --no-images
```

### 3. كمكتبة Python

```python
from pdf_to_word_arabic import pdf_to_word_advanced

# تحويل ملف
pdf_to_word_advanced("input.pdf", "output.docx", use_ocr=True)
```

## 📦 المتطلبات

### مكتبات Python
```bash
pip install -r requirements.txt
```

### برامج نظام

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install -y tesseract-ocr tesseract-ocr-ara poppler-utils
```

**Windows:**
1. حمل Tesseract من: https://github.com/UB-Mannheim/tesseract/wiki
2. حمل Poppler من: https://github.com/oschwartz10612/poppler-windows
3. أضفهم لـ PATH

**macOS:**
```bash
brew install tesseract tesseract-lang poppler
```

## 🐳 النشر بـ Docker

```bash
# بناء الصورة
docker build -t pdf-to-word-arabic .

# تشغيل الحاوية
docker run -p 8501:8501 pdf-to-word-arabic
```

## 🌐 النشر السحابي

### Railway / Render / Heroku
1. ارفع الكود على GitHub
2. اربط المستودع بالمنصة
3. حدد `streamlit run app.py` كأمر تشغيل

### Hugging Face Spaces
1. أنشئ Space جديد
2. اختر Streamlit كقالب
3. ارفع الملفات

## ⚠️ القيود

- الجداول المعقدة قد تحتاج تعديلًا يدويًا
- OCR ليس 100% دقيق (يعتمد على جودة المسح)
- الصور قد تفقد موقعها الدقيق في المستند

## 📄 الترخيص

MIT License - مجانية بالكامل للاستخدام الشخصي والتجاري

## 🤝 المساهمة

نرحب بمساهماتكم! يمكنكم:
- الإبلاغ عن الأخطاء
- اقتراح ميزات جديدة
- تحسين الكود

---

<div align="center">
  <p>صنع بحب ❤️ للعالم العربي</p>
</div>
