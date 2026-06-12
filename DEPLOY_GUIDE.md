# 🚀 دليل نشر أداة تحويل PDF إلى Word

## 📋 جدول المحتويات
1. [النشر المحلي](#النشر-المحلي)
2. [النشر السحابي](#النشر-السحابي)
3. [النشر كملف تنفيذي](#النشر-كملف-تنفيذي)
4. [النشر كتطبيق مكتبي](#النشر-كتطبيق-مكتبي)

---

## 🏠 النشر المحلي

### 1. تثبيت Python
تأكد من تثبيت Python 3.9 أو أحدث:
```bash
python --version
```

### 2. إنشاء بيئة افتراضية (موصى به)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. تثبيت المتطلبات
```bash
pip install -r requirements.txt
```

### 4. تثبيت برامج النظام

#### Ubuntu/Debian:
```bash
sudo apt-get update
sudo apt-get install -y tesseract-ocr tesseract-ocr-ara poppler-utils
```

#### Windows:
1. حمل Tesseract: https://github.com/UB-Mannheim/tesseract/wiki
2. حمل Poppler: https://github.com/oschwartz10612/poppler-windows/releases
3. أضف المسارات لـ Environment Variables

#### macOS:
```bash
brew install tesseract tesseract-lang poppler
```

### 5. تشغيل التطبيق

#### واجهة الويب (Streamlit):
```bash
streamlit run app.py
```
افتح المتصفح على: `http://localhost:8501`

#### سطر الأوامر:
```bash
python pdf_to_word_arabic.py ملفك.pdf --ocr
```

---

## ☁️ النشر السحابي

### الخيار 1: Railway (موصى به - مجاني)

1. أنشئ حساب على [railway.app](https://railway.app)
2. اربط حسابك بـ GitHub
3. أنشئ مشروع جديد ← Deploy from GitHub repo
4. اختر المستودع
5. Railway سيكتشف Dockerfile تلقائيًا
6. بعد الانتهاء، احصل على الرابط العام

**ملف `railway.json` (اختياري):**
```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "DOCKERFILE"
  },
  "deploy": {
    "startCommand": "streamlit run app.py --server.port=$PORT --server.address=0.0.0.0"
  }
}
```

---

### الخيار 2: Render (مجاني)

1. سجّل في [render.com](https://render.com)
2. أنشئ Web Service جديد
3. اربط بـ GitHub
4. اختر Docker كـ Environment
5. اضبط:
   - **Build Command:** `docker build -t pdf-to-word .`
   - **Start Command:** `docker run -p 8501:8501 pdf-to-word`

---

### الخيار 3: Hugging Face Spaces (مجاني + سهل)

1. سجّل في [huggingface.co](https://huggingface.co)
2. أنشئ Space جديد
3. اختر **Streamlit** كـ SDK
4. ارفع الملفات مباشرة أو اربط بـ Git

**ملف `README.md` للـ Space:**
```yaml
---
title: PDF to Word Arabic
emoji: 📄
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.28.0
app_file: app.py
pinned: false
---
```

---

### الخيار 4: Heroku (مجاني محدود)

1. سجّل في [heroku.com](https://heroku.com)
2. ثبّت Heroku CLI
3. شغّل الأوامر:

```bash
# تسجيل الدخول
heroku login

# إنشاء تطبيق
heroku create pdf-to-word-arabic

# إضافة buildpacks
heroku buildpacks:add heroku/python
heroku buildpacks:add --index 1 https://github.com/heroku/heroku-buildpack-apt

# رفع الكود
git push heroku main
```

**ملف `Aptfile` (لتثبيت tesseract):**
```
tesseract-ocr
 tesseract-ocr-ara
 poppler-utils
```

---

### الخيار 5: AWS / Google Cloud / Azure

للنشر على المنصات الكبرى، استخدم Docker:

```bash
# بناء الصورة
docker build -t pdf-to-word-arabic .

# تشغيل محليًا
docker run -p 8501:8501 pdf-to-word-arabic

# رفع للسحابة (مثال: AWS ECR)
aws ecr get-login-password | docker login --username AWS --password-stdin [URL]
docker tag pdf-to-word-arabic [URL]/pdf-to-word-arabic
docker push [URL]/pdf-to-word-arabic
```

---

## 💻 النشر كملف تنفيذي (Executable)

### باستخدام PyInstaller

```bash
# تثبيت PyInstaller
pip install pyinstaller

# إنشاء ملف تنفيذي واحد
pyinstaller --onefile --windowed   --add-data "pdf_to_word_arabic.py:."   --name "PDF_to_Word_Arabic"   pdf_to_word_arabic.py

# الناتج في مجلد dist/
```

### باستخدام cx_Freeze

```python
# setup.py
from cx_Freeze import setup, Executable

setup(
    name="PDF_to_Word_Arabic",
    version="1.0",
    description="أداة تحويل PDF العربي إلى Word",
    executables=[Executable("pdf_to_word_arabic.py")]
)
```

```bash
python setup.py build
```

---

## 🖥️ النشر كتطبيق مكتبي

### باستخدام PyQt6 (واجهة احترافية)

```bash
pip install PyQt6
```

**ملف `gui_app.py`:**
```python
import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                              QPushButton, QLabel, QFileDialog, QCheckBox, 
                              QProgressBar, QTextEdit)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from pdf_to_word_arabic import pdf_to_word_advanced

class ConvertThread(QThread):
    finished = pyqtSignal(bool, str)
    progress = pyqtSignal(str)

    def __init__(self, pdf_path, output_path, use_ocr, extract_images):
        super().__init__()
        self.pdf_path = pdf_path
        self.output_path = output_path
        self.use_ocr = use_ocr
        self.extract_images = extract_images

    def run(self):
        try:
            self.progress.emit("جاري التحويل...")
            result = pdf_to_word_advanced(
                self.pdf_path, 
                self.output_path,
                use_ocr=self.use_ocr,
                extract_images=self.extract_images
            )
            self.finished.emit(True, result)
        except Exception as e:
            self.finished.emit(False, str(e))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF to Word - Arabic")
        self.setGeometry(100, 100, 600, 400)

        # ... (تكملة الكود)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
```

---

## 📱 النشر كتطبيق جوال (مستقبلي)

يمكن تحويل التطبيق ليعمل على الجوال باستخدام:
- **Kivy**: لبناء تطبيقات Android/iOS
- **React Native + Python Backend**: API يعمل في الخلفية

---

## 🔒 نصائح الأمان

1. **الحد من حجم الملف:**
```python
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB
```

2. **حذف الملفات المؤقتة:**
```python
import atexit
import shutil

def cleanup():
    shutil.rmtree("/tmp/uploads", ignore_errors=True)

atexit.register(cleanup)
```

3. **Rate Limiting:**
```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=get_remote_address)
```

---

## 📊 مقارنة المنصات

| المنصة | السعر | السهولة | الأداء | ملاحظات |
|--------|-------|---------|--------|---------|
| Railway | مجاني/مدفوع | ⭐⭐⭐⭐⭐ | جيد | موصى به |
| Render | مجاني/مدفوع | ⭐⭐⭐⭐⭐ | جيد | بديل جيد |
| Hugging Face | مجاني | ⭐⭐⭐⭐⭐ | متوسط | للنماذج الأولية |
| Heroku | مجاني محدود | ⭐⭐⭐⭐ | جيد | يحتاج Aptfile |
| AWS | مدفوع | ⭐⭐⭐ | ممتاز | للاستخدام التجاري |
| VPS خاص | مدفوع | ⭐⭐ | ممتاز | تحكم كامل |

---

## 🎯 الخطوات السريعة (Railway - 5 دقائق)

```bash
# 1. أنشئ مستودع GitHub
# 2. ارفع الملفات
git init
git add .
git commit -m "Initial commit"
git push origin main

# 3. اربط Railway بالمستودع
# 4. انقر Deploy
# 5. احصل على الرابط!
```

---

هل تحتاج مساعدة في خطوة معينة؟
