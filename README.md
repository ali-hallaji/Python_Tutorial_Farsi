# آموزش جامع پایتون برای تحلیل داده‌های هواپیمایی

این مجموعه شامل 6 فایل آموزشی پایتون با مثال‌های کاربردی برای صنعت هواپیمایی است که برای نیروهای داده‌کاوی طراحی شده است.

## 📁 ساختار پروژه

```
Python Traning/
├── string_operations.py          # کار با رشته‌ها
├── list_dictionary_operations.py # کار با لیست‌ها و دیکشنری‌ها
├── functions_advanced.py         # توابع پیشرفته و ماژول‌ها
├── file_operations.py           # کار با فایل‌ها
├── data_analysis.py             # تحلیل داده‌ها با Pandas
├── visualization.py             # مصورسازی داده‌ها
└── README.md                    # این فایل
```

## 🚀 نحوه استفاده

### پیش‌نیازها

```bash
pip install pandas numpy matplotlib seaborn
```

### اجرای فایل‌ها

```bash
# اجرای هر فایل به صورت جداگانه
python string_operations.py
python list_dictionary_operations.py
python functions_advanced.py
python file_operations.py
python data_analysis.py
python visualization.py
```

## 📚 محتوای آموزشی

### 1. string_operations.py - کار با رشته‌ها

**مباحث پوشش داده شده:**
- اصول اولیه کار با رشته‌ها
- عملیات پایه (طول، تبدیل حروف، جستجو)
- جستجو و جایگزینی متن
- تقسیم و اتصال رشته‌ها
- فرمت‌بندی با f-strings
- کار با رشته‌های چندخطی
- اعتبارسنجی و پاکسازی داده‌ها
- کار با کاراکترهای فارسی و یونیکد
- Regular Expressions
- مثال‌های کاربردی: پردازش اطلاعات مسافران

**مثال‌های کلیدی:**
```python
# اعتبارسنجی کد پرواز
def validate_flight_code(code):
    if len(code) < 3:
        return False
    if not code[:2].isalpha():
        return False
    if not code[2:].isdigit():
        return False
    return True

# پاکسازی نام مسافر
def clean_passenger_name(name):
    cleaned = " ".join(name.split())
    return cleaned.title()
```

### 2. list_dictionary_operations.py - ساختارهای داده

**مباحث پوشش داده شده:**
- اصول اولیه لیست‌ها و دیکشنری‌ها
- عملیات پایه و پیشرفته
- List Comprehensions
- دیکشنری‌های تو در تو
- عملیات مجموعه‌ها (Sets)
- مثال‌های کاربردی: سیستم رزرو پرواز
- کلاس‌های مدیریت داده

**مثال‌های کلیدی:**
```python
# سیستم رزرو پرواز
class FlightBookingSystem:
    def __init__(self):
        self.flights = {}
        self.bookings = {}
        self.passengers = {}
    
    def book_flight(self, passenger_id, name, flight_id, seat):
        # منطق رزرو پرواز
        pass
```

### 3. functions_advanced.py - توابع پیشرفته

**مباحث پوشش داده شده:**
- توابع با پارامترهای پیش‌فرض و متغیر
- توابع بازگشتی (Recursive)
- توابع لامبدا و توابع مرتبه بالا
- Decorators (دکوراتورها)
- کلاس‌ها و متدها
- مدیریت خطا و Exception Handling
- ماژول‌ها و Import
- مثال‌های کاربردی: سیستم مدیریت پرواز

**مثال‌های کلیدی:**
```python
# دکوراتور برای زمان‌سنجی
def timing_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        result = func(*args, **kwargs)
        end_time = datetime.now()
        execution_time = (end_time - start_time).total_seconds()
        print(f"زمان اجرای {func.__name__}: {execution_time:.4f} ثانیه")
        return result
    return wrapper

# کلاس هواپیما
class Aircraft:
    def __init__(self, model, capacity, fuel_capacity):
        self.model = model
        self.capacity = capacity
        self.fuel_capacity = fuel_capacity
        self.current_fuel = 0
```

### 4. file_operations.py - کار با فایل‌ها

**مباحث پوشش داده شده:**
- کار با فایل‌های متنی
- فایل‌های CSV و JSON
- فایل‌های باینری (Pickle)
- مدیریت پوشه‌ها و فایل‌ها
- پردازش فایل‌های بزرگ
- سیستم لاگ‌گیری
- مثال‌های کاربردی: سیستم گزارش‌گیری

**مثال‌های کلیدی:**
```python
# سیستم گزارش‌گیری
class AirlineReportGenerator:
    def generate_daily_report(self, date, flights_data, passengers_data):
        # تولید گزارش روزانه
        pass
    
    def backup_all_data(self):
        # پشتیبان‌گیری از داده‌ها
        pass

# سیستم لاگ‌گیری
class AirlineLogger:
    def log_flight_event(self, flight_number, event, details=""):
        # ثبت رویداد پرواز
        pass
```

### 5. data_analysis.py - تحلیل داده‌ها

**مباحث پوشش داده شده:**
- اصول اولیه Pandas
- بررسی و پاکسازی داده‌ها
- عملیات پایه روی DataFrame ها
- گروه‌بندی و تجمیع داده‌ها
- ادغام DataFrame ها
- محاسبات پیشرفته
- تحلیل زمانی
- تحلیل همبستگی
- کلاس تحلیل عملکرد هواپیمایی

**مثال‌های کلیدی:**
```python
# کلاس تحلیل هواپیمایی
class AirlineAnalytics:
    def analyze_customer_segments(self):
        # تحلیل بخش‌بندی مشتریان
        pass
    
    def analyze_route_performance(self):
        # تحلیل عملکرد مسیرها
        pass
    
    def generate_insights(self):
        # تولید بینش‌های کلیدی
        pass
```

### 6. visualization.py - مصورسازی داده‌ها

**مباحث پوشش داده شده:**
- نمودارهای خطی
- نمودارهای ستونی
- نمودارهای دایره‌ای
- نمودارهای پراکندگی
- نمودارهای هیستوگرام
- نمودارهای Heatmap
- داشبورد کامل
- تنظیمات فارسی

**مثال‌های کلیدی:**
```python
# ایجاد داشبورد کامل
def create_comprehensive_dashboard():
    fig = plt.figure(figsize=(20, 12))
    # ایجاد نمودارهای مختلف
    pass

# نمودارهای مختلف
def create_line_charts():
    # نمودارهای خطی
    pass

def create_bar_charts():
    # نمودارهای ستونی
    pass
```

## 🎯 ویژگی‌های کلیدی

### 1. مثال‌های کاربردی
- تمام مثال‌ها بر اساس صنعت هواپیمایی طراحی شده‌اند
- داده‌های واقعی و قابل درک
- سناریوهای عملی و کاربردی

### 2. پوشش کامل مفاهیم
- از مفاهیم پایه تا پیشرفته
- توضیحات کامل و جامع
- مثال‌های متعدد برای هر مفهوم

### 3. کدهای تمیز و قابل فهم
- کامنت‌های فارسی
- ساختار منظم و منطقی
- نام‌گذاری مناسب متغیرها

### 4. قابلیت اجرا
- تمام کدها قابل اجرا هستند
- خطاهای احتمالی مدیریت شده‌اند
- خروجی‌های مفید و آموزنده

## 📊 داده‌های نمونه

هر فایل شامل داده‌های نمونه مناسب برای آموزش است:

- **مسافران**: اطلاعات شخصی، سن، جنسیت، کلاس پرواز
- **پروازها**: شماره پرواز، مبدا، مقصد، زمان، نوع هواپیما
- **رزروها**: اطلاعات رزرو، قیمت بلیط، روش پرداخت
- **آمار**: درآمد، نرخ اشغال، تأخیرها، عملکرد

## 🔧 نصب و راه‌اندازی

### 1. نصب پایتون
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip

# CentOS/RHEL
sudo yum install python3 python3-pip

# macOS
brew install python3
```

### 2. نصب کتابخانه‌های مورد نیاز
```bash
pip install pandas numpy matplotlib seaborn
```

### 3. اجرای فایل‌ها
```bash
# تغییر به پوشه پروژه
cd "Python Traning"

# اجرای فایل‌ها
python3 string_operations.py
python3 list_dictionary_operations.py
python3 functions_advanced.py
python3 file_operations.py
python3 data_analysis.py
python3 visualization.py
```

## 📈 خروجی‌های انتظاری

### 1. فایل‌های متنی
- گزارش‌های مسافران
- لاگ‌های سیستم
- آمار و تحلیل‌ها

### 2. فایل‌های CSV
- داده‌های خام
- نتایج تحلیل
- آمار عملکرد

### 3. فایل‌های JSON
- تنظیمات سیستم
- داده‌های پیچیده
- پیکربندی‌ها

### 4. نمودارها و تصاویر
- نمودارهای خطی
- نمودارهای ستونی
- نمودارهای دایره‌ای
- داشبوردهای کامل

## 🎓 نکات آموزشی

### 1. ترتیب مطالعه
1. ابتدا `string_operations.py` را مطالعه کنید
2. سپس `list_dictionary_operations.py`
3. بعد `functions_advanced.py`
4. سپس `file_operations.py`
5. بعد `data_analysis.py`
6. در نهایت `visualization.py`

### 2. تمرین عملی
- کدها را خودتان تایپ کنید
- پارامترها را تغییر دهید
- مثال‌های جدید اضافه کنید
- خطاها را بررسی و رفع کنید

### 3. توسعه پروژه
- داده‌های واقعی اضافه کنید
- توابع جدید بنویسید
- کلاس‌های جدید ایجاد کنید
- داشبوردهای جدید بسازید

## 🐛 رفع مشکلات رایج

### 1. مشکل فونت فارسی
```python
plt.rcParams['font.family'] = 'DejaVu Sans'
```

### 2. مشکل encoding
```python
with open('file.txt', 'w', encoding='utf-8') as f:
    f.write(content)
```

### 3. مشکل import
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
```

## 📞 پشتیبانی

برای سوالات و مشکلات:
1. ابتدا کدها را با دقت بررسی کنید
2. خطاهای احتمالی را رفع کنید
3. مستندات پایتون را مطالعه کنید
4. از منابع آنلاین کمک بگیرید

## 🚀 توسعه آینده

### ویژگی‌های پیشنهادی:
- اضافه کردن Machine Learning
- ایجاد API برای داده‌ها
- اضافه کردن دیتابیس
- ایجاد وب اپلیکیشن
- اضافه کردن تست‌های خودکار

---

**نکته مهم**: این مجموعه آموزشی برای یادگیری و توسعه مهارت‌های پایتون در زمینه تحلیل داده‌های هواپیمایی طراحی شده است. تمام کدها قابل اجرا و قابل توسعه هستند.

**موفق باشید! 🎉**
