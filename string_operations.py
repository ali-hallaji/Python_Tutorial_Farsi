# -*- coding: utf-8 -*-
"""
آموزش کار با رشته‌ها (Strings) در پایتون
مثال‌های کاربردی برای صنعت هواپیمایی
"""

# =============================================================================
# 1. اصول اولیه کار با رشته‌ها
# =============================================================================

# تعریف رشته‌ها
airline_name = "ایران ایر"
flight_code = "IR123"
destination = "تهران - استانبول"

print("نام شرکت هواپیمایی:", airline_name)
print("کد پرواز:", flight_code)
print("مقصد:", destination)

# =============================================================================
# 2. عملیات پایه روی رشته‌ها
# =============================================================================

# طول رشته
print(f"طول نام شرکت: {len(airline_name)}")

# تبدیل به حروف بزرگ و کوچک
print(f"نام شرکت با حروف بزرگ: {airline_name.upper()}")
print(f"کد پرواز با حروف کوچک: {flight_code.lower()}")

# بررسی شروع و پایان رشته
print(f"آیا نام شرکت با 'ایران' شروع می‌شود؟ {airline_name.startswith('ایران')}")
print(f"آیا کد پرواز با '123' تمام می‌شود؟ {flight_code.endswith('123')}")

# =============================================================================
# 3. جستجو و جایگزینی در رشته‌ها
# =============================================================================

# جستجوی کلمه در رشته
passenger_info = "مسافر: احمد محمدی - کد ملی: 1234567890 - کلاس: اقتصادی"
if "احمد" in passenger_info:
    print("مسافر احمد در سیستم موجود است")

# جایگزینی متن
updated_info = passenger_info.replace("اقتصادی", "تجاری")
print("اطلاعات به‌روزرسانی شده:", updated_info)

# =============================================================================
# 4. تقسیم و اتصال رشته‌ها
# =============================================================================

# تقسیم رشته بر اساس جداکننده
flight_details = "IR123,تهران,استانبول,14:30,16:45,اقتصادی"
details_list = flight_details.split(",")
print("جزئیات پرواز:", details_list)

# اتصال رشته‌ها
aircraft_info = ["بوئینگ", "737", "MAX", "8"]
aircraft_model = " ".join(aircraft_info)
print("مدل هواپیما:", aircraft_model)

# =============================================================================
# 5. فرمت‌بندی رشته‌ها (f-strings)
# =============================================================================

# اطلاعات پرواز
flight_number = "IR456"
origin = "تهران"
destination = "دبی"
departure_time = "08:30"
arrival_time = "11:45"
duration = "3:15"

# فرمت‌بندی با f-string
flight_summary = f"""
پرواز {flight_number}
از {origin} به {destination}
خروج: {departure_time} | ورود: {arrival_time}
مدت پرواز: {duration}
"""

print(flight_summary)

# =============================================================================
# 6. کار با رشته‌های چندخطی
# =============================================================================

# اطلاعات مسافر
passenger_data = """
نام: علی رضایی
کد ملی: 1234567890
شماره تلفن: 09123456789
آدرس: تهران، خیابان ولیعصر
"""

print("اطلاعات مسافر:", passenger_data.strip())

# =============================================================================
# 7. اعتبارسنجی و پاکسازی داده‌ها
# =============================================================================

def validate_flight_code(code):
    """اعتبارسنجی کد پرواز"""
    if len(code) < 3:
        return False
    if not code[:2].isalpha():
        return False
    if not code[2:].isdigit():
        return False
    return True

def clean_passenger_name(name):
    """پاکسازی نام مسافر"""
    # حذف فاصله‌های اضافی
    cleaned = " ".join(name.split())
    # تبدیل به حالت استاندارد
    return cleaned.title()

# تست توابع
test_codes = ["IR123", "AB45", "123", "ABC", "IR12A"]
for code in test_codes:
    print(f"کد {code} معتبر است: {validate_flight_code(code)}")

dirty_name = "  احمد   محمدی  "
clean_name = clean_passenger_name(dirty_name)
print(f"نام پاک‌سازی شده: '{clean_name}'")

# =============================================================================
# 8. کار با کاراکترهای خاص و یونیکد
# =============================================================================

# کار با کاراکترهای فارسی
persian_airports = {
    "تهران": "IKA",
    "مشهد": "MHD", 
    "اصفهان": "IFN",
    "شیراز": "SYZ"
}

for city, code in persian_airports.items():
    print(f"{city} -> {code}")

# =============================================================================
# 9. مثال کاربردی: پردازش اطلاعات مسافران
# =============================================================================

def process_passenger_data(raw_data):
    """پردازش اطلاعات خام مسافران"""
    passengers = []
    
    for line in raw_data.strip().split('\n'):
        if line.strip():
            parts = line.split('|')
            if len(parts) >= 4:
                passenger = {
                    'name': parts[0].strip(),
                    'national_id': parts[1].strip(),
                    'seat': parts[2].strip(),
                    'class': parts[3].strip()
                }
                passengers.append(passenger)
    
    return passengers

# داده‌های نمونه
sample_data = """
احمد محمدی|1234567890|12A|اقتصادی
فاطمه احمدی|0987654321|15B|تجاری
علی رضایی|1122334455|8C|اقتصادی
"""

passengers = process_passenger_data(sample_data)
print("\nلیست مسافران:")
for i, p in enumerate(passengers, 1):
    print(f"{i}. {p['name']} - صندلی: {p['seat']} - کلاس: {p['class']}")

# =============================================================================
# 10. مثال پیشرفته: تولید گزارش پرواز
# =============================================================================

def generate_flight_report(flight_data):
    """تولید گزارش کامل پرواز"""
    report = f"""
{'='*50}
گزارش پرواز {flight_data['flight_number']}
{'='*50}

مبدا: {flight_data['origin']}
مقصد: {flight_data['destination']}
تاریخ: {flight_data['date']}
زمان خروج: {flight_data['departure']}
زمان ورود: {flight_data['arrival']}

هواپیما: {flight_data['aircraft']}
ظرفیت: {flight_data['capacity']} مسافر
مسافران حاضر: {flight_data['passengers_count']} نفر

وضعیت: {flight_data['status']}
{'='*50}
"""
    return report

# داده‌های پرواز
flight_info = {
    'flight_number': 'IR789',
    'origin': 'تهران (IKA)',
    'destination': 'استانبول (IST)',
    'date': '1403/01/15',
    'departure': '14:30',
    'arrival': '17:45',
    'aircraft': 'بوئینگ 737-800',
    'capacity': 180,
    'passengers_count': 165,
    'status': 'در حال پرواز'
}

print(generate_flight_report(flight_info))

# =============================================================================
# 11. کار با الگوهای متن (Regular Expressions)
# =============================================================================

import re

def extract_flight_info(text):
    """استخراج اطلاعات پرواز از متن"""
    # الگو برای کد پرواز
    flight_pattern = r'([A-Z]{2}\d{3,4})'
    # الگو برای زمان
    time_pattern = r'(\d{1,2}:\d{2})'
    # الگو برای شماره تلفن
    phone_pattern = r'(\d{11})'
    
    flight_match = re.search(flight_pattern, text)
    time_matches = re.findall(time_pattern, text)
    phone_match = re.search(phone_pattern, text)
    
    return {
        'flight_code': flight_match.group(1) if flight_match else None,
        'times': time_matches,
        'phone': phone_match.group(1) if phone_match else None
    }

# تست استخراج اطلاعات
sample_text = "پرواز IR456 از تهران ساعت 08:30 به دبی ساعت 11:45. تماس: 09123456789"
extracted = extract_flight_info(sample_text)
print(f"\nاطلاعات استخراج شده: {extracted}")

print("\n" + "="*60)
print("آموزش کار با رشته‌ها تکمیل شد!")
print("="*60)
