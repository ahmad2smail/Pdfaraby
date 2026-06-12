# 🚀 دليل النشر على Render (خطوة بخطوة)

## 📋 المتطلبات
- حساب GitHub (مجاني)
- حساب Render (مجاني)

---

## الخطوة 1: إنشاء مستودع GitHub (2 دقيقة)

### 1.1 أنشئ مستودع جديد
1. اذهب إلى https://github.com/new
2. اسم المستودع: `pdf-to-word-arabic`
3. اجعله **Public**
4. ✅ أضف `README.md`
5. انقر **Create repository**

### 1.2 ارفع الملفات
```bash
# في جهازك المحلي
git clone https://github.com/YOUR_USERNAME/pdf-to-word-arabic.git
cd pdf-to-word-arabic

# انسخ جميع ملفات المشروع هنا
# (app.py, pdf_to_word_arabic.py, Dockerfile, requirements.txt, ...)

# ارفع الملفات
git add .
git commit -m "Initial commit - v1.0.0"
git push origin main
```

**أو ارفع يدويًا:**
1. اذهب إلى مستودعك على GitHub
2. انقر **Add file** → **Upload files**
3. اسحب الملفات أو اخترها
4. انقر **Commit changes**

---

## الخطوة 2: ربط Render بـ GitHub (2 دقيقة)

### 2.1 أنشئ حساب Render
1. اذهب إلى https://render.com
2. سجّل بحساب GitHub (أسهل)
3. أكمل التسجيل

### 2.2 أنشئ Web Service جديد
1. في لوحة التحكم، انقر **New +**
2. اختر **Web Service**
3. اربط حساب GitHub
4. اختر مستودع `pdf-to-word-arabic`

---

## الخطوة 3: إعدادات النشر (3 دقائق)

### 3.1 املأ الإعدادات:

| الحقل | القيمة |
|-------|--------|
| **Name** | `pdf-to-word-arabic` |
| **Region** | `Frankfurt (EU Central)` (أقرب للعرب) |
| **Branch** | `main` |
| **Runtime** | `Docker` |
| **Plan** | `Free` |

### 3.2 Render سيكتشف Dockerfile تلقائيًا!

لا تحتاج إعدادات إضافية لأننا أنشأنا `render.yaml`

### 3.3 انقر **Create Web Service**

---

## الخطوة 4: انتظر البناء (5-10 دقائق)

### ما يحدث:
1. Render يستنسخ المستودع
2. يبني صورة Docker (يُثبت tesseract + poppler)
3. يُثبت مكتبات Python
4. يُشغّل التطبيق

### تابع التقدم:
- في صفحة الخدمة، انقر **Logs**
- انتظر حتى ترى: `Your service is live 🎉`

---

## الخطوة 5: اختبار التطبيق (1 دقيقة)

### 5.1 احصل على الرابط
- الرابط يظهر تلقائيًا: `https://pdf-to-word-arabic.onrender.com`

### 5.2 اختبر التطبيق
1. افتح الرابط في المتصفح
2. ارفع ملف PDF تجريبي
3. اضغط "بدء التحويل"
4. حمّل ملف Word الناتج

---

## 🔧 حل المشاكل الشائعة

### المشكلة 1: "Build failed"
**السبب:** غالبًا مشكلة في Dockerfile

**الحل:**
```bash
# تأكد من أن Dockerfile يبدأ بـ:
FROM python:3.11-slim

# وتثبيت tesseract:
RUN apt-get update && apt-get install -y \
    tesseract-ocr tesseract-ocr-ara poppler-utils
```

### المشكلة 2: "Service crashed"
**السبب:** الذاكرة غير كافية (الخطة المجانية 512 MB)

**الحل:**
- قلل حجم الملفات المُعالجة
- عطل OCR إذا لم يكن ضروريًا
- ارفع إلى خطة `Starter` (7$/شهر)

### المشكلة 3: "Tesseract not found"
**السبب:** لم يُثبت tesseract بشكل صحيح

**الحل:**
```dockerfile
# في Dockerfile، تأكد من:
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-ara \
    poppler-utils \
    && rm -rf /var/lib/apt/lists/*
```

### المشكلة 4: التطبيق يتوقف بعد فترة
**السبب:** Render يُسبت الخدمات المجانية بعد 15 دقيقة من عدم النشاط

**الحل:**
- الخطة المجانية تُستيقظ تلقائيًا عند أول زيارة (يستغرق 30 ثانية)
- أو ارفع إلى خطة مدفوعة

---

## 🔄 التحديثات المستقبلية

### لتحديث التطبيق:
```bash
# عدّل الملفات محليًا
git add .
git commit -m "Update: إضافة ميزة جديدة"
git push origin main
```

Render يُعيد البناء تلقائيًا! 🎉

---

## 📊 مقارنة الخطط

| الميزة | Free | Starter ($7) | Standard ($25) |
|--------|------|--------------|----------------|
| **RAM** | 512 MB | 1 GB | 2 GB |
| **CPU** | مشترك | مشترك | مشترك |
| **SSD** | 0.5 GB | 1 GB | 2 GB |
| **Bandwidth** | 100 GB | 1 TB | 2 TB |
| **Sleep** | بعد 15 دقيقة | لا ينام | لا ينام |
| **Custom Domain** | ❌ | ✅ | ✅ |

**للاستخدام الشخصي:** Free كافية
**للاستخدام التجاري:** Starter أو أعلى

---

## 🎯 الخطوات السريعة (الملخص)

```bash
# 1. أنشئ مستودع GitHub
# 2. ارفع الملفات
# 3. اذهب إلى render.com
# 4. New + → Web Service
# 5. اختر المستودع
# 6. اضبط Runtime = Docker
# 7. انقر Create
# 8. انتظر 5-10 دقائق
# 9. 🎉 جاهز!
```

---

## 📞 دعم Render

- **التوثيق:** https://render.com/docs
- **المنتدى:** https://community.render.com
- **البريد:** support@render.com

---

هل تحتاج مساعدة في خطوة معينة؟
