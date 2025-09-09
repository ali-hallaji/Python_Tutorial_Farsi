# -*- coding: utf-8 -*-
"""
آموزش کار با فایل‌ها در پایتون
مثال‌های کاربردی برای پردازش داده‌های هواپیمایی
"""

import os
import json
import csv
import pickle
from datetime import datetime
from pathlib import Path

# =============================================================================
# 1. اصول اولیه کار با فایل‌ها
# =============================================================================

def create_sample_data():
    """ایجاد داده‌های نمونه برای آموزش"""
    
    # ایجاد پوشه‌های مورد نیاز
    data_dir = Path("airline_data")
    data_dir.mkdir(exist_ok=True)
    
    # داده‌های نمونه مسافران
    passengers_data = [
        {"id": "P001", "name": "احمد محمدی", "national_id": "1234567890", "phone": "09123456789"},
        {"id": "P002", "name": "فاطمه احمدی", "national_id": "0987654321", "phone": "09187654321"},
        {"id": "P003", "name": "علی رضایی", "national_id": "1122334455", "phone": "09111223344"},
        {"id": "P004", "name": "زهرا کریمی", "national_id": "5566778899", "phone": "09555667788"},
        {"id": "P005", "name": "محمد حسینی", "national_id": "9988776655", "phone": "09998877665"}
    ]
    
    # داده‌های نمونه پروازها
    flights_data = [
        {"flight_number": "IR123", "origin": "تهران", "destination": "مشهد", "departure": "08:00", "arrival": "09:30"},
        {"flight_number": "IR456", "origin": "تهران", "destination": "اصفهان", "departure": "14:00", "arrival": "15:15"},
        {"flight_number": "IR789", "origin": "مشهد", "destination": "تهران", "departure": "16:00", "arrival": "17:30"},
        {"flight_number": "IR101", "origin": "اصفهان", "destination": "شیراز", "departure": "10:30", "arrival": "11:45"}
    ]
    
    return passengers_data, flights_data

# =============================================================================
# 2. کار با فایل‌های متنی
# =============================================================================

def write_text_file(filename, content):
    """نوشتن در فایل متنی"""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"فایل {filename} با موفقیت ایجاد شد")
    except Exception as e:
        print(f"خطا در نوشتن فایل: {e}")

def read_text_file(filename):
    """خواندن از فایل متنی"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        print(f"فایل {filename} یافت نشد")
        return None
    except Exception as e:
        print(f"خطا در خواندن فایل: {e}")
        return None

def append_to_file(filename, content):
    """اضافه کردن به فایل موجود"""
    try:
        with open(filename, 'a', encoding='utf-8') as file:
            file.write(content)
        print(f"محتوا به فایل {filename} اضافه شد")
    except Exception as e:
        print(f"خطا در اضافه کردن به فایل: {e}")

# تست توابع فایل متنی
passengers_data, flights_data = create_sample_data()

# ایجاد گزارش مسافران
passengers_report = "گزارش مسافران\n" + "="*30 + "\n"
for passenger in passengers_data:
    passengers_report += f"شناسه: {passenger['id']}\n"
    passengers_report += f"نام: {passenger['name']}\n"
    passengers_report += f"کد ملی: {passenger['national_id']}\n"
    passengers_report += f"تلفن: {passenger['phone']}\n"
    passengers_report += "-" * 20 + "\n"

write_text_file("airline_data/passengers_report.txt", passengers_report)

# خواندن و نمایش فایل
content = read_text_file("airline_data/passengers_report.txt")
if content:
    print("محتوای فایل گزارش مسافران:")
    print(content)

# =============================================================================
# 3. کار با فایل‌های CSV
# =============================================================================

def write_csv_file(filename, data, fieldnames):
    """نوشتن فایل CSV"""
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        print(f"فایل CSV {filename} ایجاد شد")
    except Exception as e:
        print(f"خطا در ایجاد فایل CSV: {e}")

def read_csv_file(filename):
    """خواندن فایل CSV"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            data = list(reader)
        return data
    except FileNotFoundError:
        print(f"فایل {filename} یافت نشد")
        return None
    except Exception as e:
        print(f"خطا در خواندن فایل CSV: {e}")
        return None

# ایجاد فایل CSV برای مسافران
passengers_fieldnames = ["id", "name", "national_id", "phone"]
write_csv_file("airline_data/passengers.csv", passengers_data, passengers_fieldnames)

# ایجاد فایل CSV برای پروازها
flights_fieldnames = ["flight_number", "origin", "destination", "departure", "arrival"]
write_csv_file("airline_data/flights.csv", flights_data, flights_fieldnames)

# خواندن و نمایش داده‌های CSV
passengers_csv = read_csv_file("airline_data/passengers.csv")
if passengers_csv:
    print("\nداده‌های مسافران از CSV:")
    for passenger in passengers_csv[:3]:  # نمایش 3 مورد اول
        print(passenger)

# =============================================================================
# 4. کار با فایل‌های JSON
# =============================================================================

def write_json_file(filename, data):
    """نوشتن فایل JSON"""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        print(f"فایل JSON {filename} ایجاد شد")
    except Exception as e:
        print(f"خطا در ایجاد فایل JSON: {e}")

def read_json_file(filename):
    """خواندن فایل JSON"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        print(f"فایل {filename} یافت نشد")
        return None
    except Exception as e:
        print(f"خطا در خواندن فایل JSON: {e}")
        return None

# ایجاد ساختار پیچیده JSON
airline_system_data = {
    "airline_info": {
        "name": "ایران ایر",
        "code": "IR",
        "headquarters": "تهران",
        "established": 1962
    },
    "aircrafts": [
        {"id": "A001", "model": "Boeing 737", "capacity": 180, "status": "active"},
        {"id": "A002", "model": "Airbus A320", "capacity": 150, "status": "active"},
        {"id": "A003", "model": "Boeing 777", "capacity": 300, "status": "maintenance"}
    ],
    "routes": [
        {"origin": "تهران", "destination": "مشهد", "frequency": "daily", "duration": "1:30"},
        {"origin": "تهران", "destination": "اصفهان", "frequency": "daily", "duration": "1:15"},
        {"origin": "تهران", "destination": "شیراز", "frequency": "daily", "duration": "1:45"}
    ],
    "statistics": {
        "total_flights": 150,
        "total_passengers": 25000,
        "on_time_percentage": 85.5
    }
}

write_json_file("airline_data/airline_system.json", airline_system_data)

# خواندن و پردازش JSON
system_data = read_json_file("airline_data/airline_system.json")
if system_data:
    print("\nاطلاعات سیستم هواپیمایی:")
    print(f"نام شرکت: {system_data['airline_info']['name']}")
    print(f"تعداد هواپیماها: {len(system_data['aircrafts'])}")
    print(f"درصد پروازهای به موقع: {system_data['statistics']['on_time_percentage']}%")

# =============================================================================
# 5. کار با فایل‌های باینری (Pickle)
# =============================================================================

def save_pickle_file(filename, data):
    """ذخیره داده در فایل Pickle"""
    try:
        with open(filename, 'wb') as file:
            pickle.dump(data, file)
        print(f"داده در فایل {filename} ذخیره شد")
    except Exception as e:
        print(f"خطا در ذخیره فایل Pickle: {e}")

def load_pickle_file(filename):
    """بارگذاری داده از فایل Pickle"""
    try:
        with open(filename, 'rb') as file:
            data = pickle.load(file)
        return data
    except FileNotFoundError:
        print(f"فایل {filename} یافت نشد")
        return None
    except Exception as e:
        print(f"خطا در بارگذاری فایل Pickle: {e}")
        return None

# ذخیره داده‌های پیچیده
complex_data = {
    "flight_objects": flights_data,
    "passenger_objects": passengers_data,
    "metadata": {
        "created_at": datetime.now().isoformat(),
        "version": "1.0",
        "total_records": len(passengers_data) + len(flights_data)
    }
}

save_pickle_file("airline_data/airline_data.pkl", complex_data)

# بارگذاری و نمایش داده‌های Pickle
loaded_data = load_pickle_file("airline_data/airline_data.pkl")
if loaded_data:
    print(f"\nداده‌های بارگذاری شده از Pickle:")
    print(f"تاریخ ایجاد: {loaded_data['metadata']['created_at']}")
    print(f"تعداد کل رکوردها: {loaded_data['metadata']['total_records']}")

# =============================================================================
# 6. مدیریت پوشه‌ها و فایل‌ها
# =============================================================================

def list_files_in_directory(directory):
    """لیست کردن فایل‌های موجود در پوشه"""
    try:
        files = os.listdir(directory)
        return files
    except Exception as e:
        print(f"خطا در لیست کردن فایل‌ها: {e}")
        return []

def get_file_info(filename):
    """دریافت اطلاعات فایل"""
    try:
        stat = os.stat(filename)
        return {
            "size": stat.st_size,
            "created": datetime.fromtimestamp(stat.st_ctime),
            "modified": datetime.fromtimestamp(stat.st_mtime)
        }
    except Exception as e:
        print(f"خطا در دریافت اطلاعات فایل: {e}")
        return None

def create_backup(filename):
    """ایجاد پشتیبان از فایل"""
    try:
        backup_name = f"{filename}.backup"
        with open(filename, 'r', encoding='utf-8') as original:
            with open(backup_name, 'w', encoding='utf-8') as backup:
                backup.write(original.read())
        print(f"پشتیبان {backup_name} ایجاد شد")
    except Exception as e:
        print(f"خطا در ایجاد پشتیبان: {e}")

# تست توابع مدیریت فایل
files = list_files_in_directory("airline_data")
print(f"\nفایل‌های موجود در پوشه airline_data: {files}")

if files:
    first_file = f"airline_data/{files[0]}"
    file_info = get_file_info(first_file)
    if file_info:
        print(f"\nاطلاعات فایل {files[0]}:")
        print(f"اندازه: {file_info['size']} بایت")
        print(f"تاریخ ایجاد: {file_info['created']}")
        print(f"تاریخ تغییر: {file_info['modified']}")

# ایجاد پشتیبان
create_backup("airline_data/passengers_report.txt")

# =============================================================================
# 7. پردازش فایل‌های بزرگ
# =============================================================================

def process_large_file(filename, chunk_size=1024):
    """پردازش فایل‌های بزرگ به صورت تکه‌ای"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            while True:
                chunk = file.read(chunk_size)
                if not chunk:
                    break
                # پردازش تکه
                yield chunk
    except Exception as e:
        print(f"خطا در پردازش فایل: {e}")

def count_lines_in_file(filename):
    """شمارش خطوط فایل"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return sum(1 for line in file)
    except Exception as e:
        print(f"خطا در شمارش خطوط: {e}")
        return 0

def search_in_file(filename, search_term):
    """جستجو در فایل"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, 1):
                if search_term in line:
                    yield line_num, line.strip()
    except Exception as e:
        print(f"خطا در جستجو: {e}")

# تست توابع پردازش فایل
line_count = count_lines_in_file("airline_data/passengers_report.txt")
print(f"\nتعداد خطوط در فایل گزارش: {line_count}")

print("\nجستجوی 'احمد' در فایل گزارش:")
for line_num, line in search_in_file("airline_data/passengers_report.txt", "احمد"):
    print(f"خط {line_num}: {line}")

# =============================================================================
# 8. مثال کاربردی: سیستم گزارش‌گیری هواپیمایی
# =============================================================================

class AirlineReportGenerator:
    """سیستم تولید گزارش‌های هواپیمایی"""
    
    def __init__(self, data_directory="airline_data"):
        self.data_dir = Path(data_directory)
        self.data_dir.mkdir(exist_ok=True)
    
    def generate_daily_report(self, date, flights_data, passengers_data):
        """تولید گزارش روزانه"""
        report_content = f"""
گزارش روزانه پروازها - {date}
{'='*50}

خلاصه:
- تعداد پروازها: {len(flights_data)}
- تعداد مسافران: {len(passengers_data)}
- تاریخ گزارش: {datetime.now().strftime('%Y/%m/%d %H:%M')}

جزئیات پروازها:
"""
        
        for flight in flights_data:
            report_content += f"""
پرواز {flight['flight_number']}:
  مبدا: {flight['origin']}
  مقصد: {flight['destination']}
  زمان خروج: {flight['departure']}
  زمان ورود: {flight['arrival']}
"""
        
        report_content += f"""
جزئیات مسافران:
"""
        for passenger in passengers_data:
            report_content += f"""
مسافر {passenger['id']}:
  نام: {passenger['name']}
  کد ملی: {passenger['national_id']}
  تلفن: {passenger['phone']}
"""
        
        # ذخیره گزارش
        report_filename = self.data_dir / f"daily_report_{date.replace('/', '_')}.txt"
        with open(report_filename, 'w', encoding='utf-8') as file:
            file.write(report_content)
        
        return report_filename
    
    def generate_statistics_csv(self, data, filename):
        """تولید فایل CSV آمار"""
        fieldnames = ["metric", "value", "date"]
        stats_data = [
            {"metric": "total_flights", "value": len(data.get('flights', [])), "date": datetime.now().strftime('%Y-%m-%d')},
            {"metric": "total_passengers", "value": len(data.get('passengers', [])), "date": datetime.now().strftime('%Y-%m-%d')},
            {"metric": "on_time_percentage", "value": 85.5, "date": datetime.now().strftime('%Y-%m-%d')},
            {"metric": "revenue", "value": 125000000, "date": datetime.now().strftime('%Y-%m-%d')}
        ]
        
        csv_path = self.data_dir / filename
        write_csv_file(csv_path, stats_data, fieldnames)
        return csv_path
    
    def backup_all_data(self):
        """پشتیبان‌گیری از تمام داده‌ها"""
        backup_dir = self.data_dir / "backup"
        backup_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        for file_path in self.data_dir.glob("*.txt"):
            backup_path = backup_dir / f"{file_path.stem}_{timestamp}{file_path.suffix}"
            with open(file_path, 'r', encoding='utf-8') as original:
                with open(backup_path, 'w', encoding='utf-8') as backup:
                    backup.write(original.read())
        
        print(f"پشتیبان‌گیری در {backup_dir} انجام شد")
        return backup_dir

# تست سیستم گزارش‌گیری
report_generator = AirlineReportGenerator()

# تولید گزارش روزانه
daily_report = report_generator.generate_daily_report(
    "1403/01/15", 
    flights_data, 
    passengers_data
)
print(f"\nگزارش روزانه در {daily_report} ایجاد شد")

# تولید آمار CSV
stats_data = {"flights": flights_data, "passengers": passengers_data}
stats_csv = report_generator.generate_statistics_csv(stats_data, "daily_statistics.csv")
print(f"فایل آمار در {stats_csv} ایجاد شد")

# پشتیبان‌گیری
backup_location = report_generator.backup_all_data()

# =============================================================================
# 9. کار با فایل‌های لاگ
# =============================================================================

class AirlineLogger:
    """سیستم لاگ‌گیری هواپیمایی"""
    
    def __init__(self, log_file="airline_data/flight_logs.txt"):
        self.log_file = log_file
    
    def log_event(self, event_type, message, level="INFO"):
        """ثبت رویداد در لاگ"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] [{level}] [{event_type}] {message}\n"
        
        with open(self.log_file, 'a', encoding='utf-8') as file:
            file.write(log_entry)
    
    def log_flight_event(self, flight_number, event, details=""):
        """ثبت رویداد پرواز"""
        message = f"پرواز {flight_number}: {event}"
        if details:
            message += f" - {details}"
        self.log_event("FLIGHT", message)
    
    def log_passenger_event(self, passenger_id, event, details=""):
        """ثبت رویداد مسافر"""
        message = f"مسافر {passenger_id}: {event}"
        if details:
            message += f" - {details}"
        self.log_event("PASSENGER", message)
    
    def read_recent_logs(self, lines=10):
        """خواندن آخرین لاگ‌ها"""
        try:
            with open(self.log_file, 'r', encoding='utf-8') as file:
                all_lines = file.readlines()
                return all_lines[-lines:]
        except FileNotFoundError:
            return []

# تست سیستم لاگ
logger = AirlineLogger()

# ثبت رویدادهای مختلف
logger.log_flight_event("IR123", "تایید شد", "پرواز آماده برای خروج")
logger.log_flight_event("IR123", "خروج", "زمان: 08:05")
logger.log_passenger_event("P001", "رزرو", "صندلی 12A")
logger.log_passenger_event("P002", "چک این", "زمان: 07:30")
logger.log_event("SYSTEM", "سیستم به‌روزرسانی شد", "WARNING")

# خواندن آخرین لاگ‌ها
recent_logs = logger.read_recent_logs(5)
print("\nآخرین لاگ‌ها:")
for log in recent_logs:
    print(log.strip())

print("\n" + "="*60)
print("آموزش کار با فایل‌ها تکمیل شد!")
print("="*60)
