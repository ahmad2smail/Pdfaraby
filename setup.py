from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pdf-to-word-arabic",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="أداة تحويل PDF العربي إلى Word",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/pdf-to-word-arabic",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.9",
    install_requires=[
        "pdfplumber>=0.11.0",
        "python-docx>=1.1.0",
        "Pillow>=10.0.0",
        "arabic-reshaper>=3.0.0",
        "python-bidi>=0.4.0",
        "pytesseract>=0.3.10",
        "pdf2image>=1.16.0",
        "opencv-python-headless>=4.8.0",
        "lxml>=4.9.0",
        "numpy>=1.24.0",
    ],
    extras_require={
        "web": ["streamlit>=1.28.0"],
        "dev": ["pytest", "black", "flake8"],
    },
    entry_points={
        "console_scripts": [
            "pdf-to-word-arabic=pdf_to_word_arabic:main",
        ],
    },
)
