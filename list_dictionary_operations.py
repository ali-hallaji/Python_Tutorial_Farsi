# -*- coding: utf-8 -*-
"""
آموزش کار با لیست‌ها و دیکشنری‌ها در پایتون
مثال‌های کاربردی برای تحلیل داده‌های هواپیمایی
"""

# =============================================================================
# 1. اصول اولیه کار با لیست‌ها
# =============================================================================

# تعریف لیست‌های مختلف
airports = ["تهران", "مشهد", "اصفهان", "شیراز", "تبریز"]
flight_numbers = ["IR123", "IR456", "IR789", "IR101", "IR202"]
passenger_ages = [25, 34, 45, 28, 67, 23, 41, 55]

print("فرودگاه‌ها:", airports)
print("شماره پروازها:", flight_numbers)
print("سن مسافران:", passenger_ages)

# =============================================================================
# 2. عملیات پایه روی لیست‌ها
# =============================================================================

# دسترسی به عناصر
print(f"اولین فرودگاه: {airports[0]}")
print(f"آخرین فرودگاه: {airports[-1]}")
print(f"فرودگاه‌های 2 تا 4: {airports[1:4]}")

# اضافه کردن عناصر
airports.append("کرمان")
airports.insert(0, "اهواز")
print("فرودگاه‌ها پس از اضافه کردن:", airports)

# حذف عناصر
removed_airport = airports.pop(2)
print(f"فرودگاه حذف شده: {removed_airport}")
print("فرودگاه‌ها پس از حذف:", airports)

# =============================================================================
# 3. عملیات پیشرفته روی لیست‌ها
# =============================================================================

# مرتب‌سازی
sorted_ages = sorted(passenger_ages)
print("سن‌های مرتب شده:", sorted_ages)

# معکوس کردن
reversed_flights = flight_numbers[::-1]
print("پروازها به صورت معکوس:", reversed_flights)

# شمارش و جستجو
print(f"تعداد فرودگاه‌ها: {len(airports)}")
print(f"آیا مشهد در لیست است؟ {'مشهد' in airports}")

# =============================================================================
# 4. List Comprehensions (فهم لیست)
# =============================================================================

# ایجاد لیست سن‌های بالای 30
adult_passengers = [age for age in passenger_ages if age >= 30]
print("مسافران بالای 30 سال:", adult_passengers)

# ایجاد لیست مربع سن‌ها
age_squares = [age**2 for age in passenger_ages]
print("مربع سن‌ها:", age_squares)

# ایجاد لیست با شرط پیچیده
flight_categories = ["داخلی" if "IR" in flight else "بین‌المللی" for flight in flight_numbers]
print("دسته‌بندی پروازها:", flight_categories)

# =============================================================================
# 5. اصول اولیه کار با دیکشنری‌ها
# =============================================================================

# تعریف دیکشنری‌های مختلف
aircraft_info = {
    "مدل": "بوئینگ 737",
    "ظرفیت": 180,
    "سال ساخت": 2020,
    "شرکت": "ایران ایر"
}

flight_schedule = {
    "IR123": "تهران-مشهد",
    "IR456": "تهران-اصفهان", 
    "IR789": "تهران-شیراز",
    "IR101": "مشهد-تهران"
}

print("اطلاعات هواپیما:", aircraft_info)
print("برنامه پروازها:", flight_schedule)

# =============================================================================
# 6. عملیات روی دیکشنری‌ها
# =============================================================================

# دسترسی به مقادیر
print(f"ظرفیت هواپیما: {aircraft_info['ظرفیت']}")
print(f"مسیر پرواز IR123: {flight_schedule.get('IR123', 'پرواز یافت نشد')}")

# اضافه و تغییر مقادیر
aircraft_info["کد هواپیما"] = "B737-800"
aircraft_info["ظرفیت"] = 200  # تغییر مقدار موجود
print("اطلاعات به‌روزرسانی شده:", aircraft_info)

# حذف کلید
removed_route = flight_schedule.pop("IR101")
print(f"مسیر حذف شده: {removed_route}")
print("برنامه پروازها پس از حذف:", flight_schedule)

# =============================================================================
# 7. کار با دیکشنری‌های تو در تو
# =============================================================================

# دیکشنری پیچیده برای اطلاعات پرواز
flight_details = {
    "IR123": {
        "مبدا": "تهران",
        "مقصد": "مشهد",
        "زمان خروج": "08:00",
        "زمان ورود": "09:30",
        "هواپیما": "بوئینگ 737",
        "مسافران": 165
    },
    "IR456": {
        "مبدا": "تهران",
        "مقصد": "اصفهان",
        "زمان خروج": "14:00",
        "زمان ورود": "15:15",
        "هواپیما": "ایرباس A320",
        "مسافران": 142
    }
}

print("جزئیات پرواز IR123:")
for key, value in flight_details["IR123"].items():
    print(f"  {key}: {value}")

# =============================================================================
# 8. عملیات پیشرفته روی دیکشنری‌ها
# =============================================================================

# دریافت تمام کلیدها و مقادیر
print("کلیدهای اطلاعات هواپیما:", list(aircraft_info.keys()))
print("مقادیر اطلاعات هواپیما:", list(aircraft_info.values()))

# ادغام دیکشنری‌ها
additional_info = {"رنگ": "سفید", "موتور": "CFM56"}
aircraft_info.update(additional_info)
print("اطلاعات کامل هواپیما:", aircraft_info)

# =============================================================================
# 9. مثال کاربردی: مدیریت مسافران پرواز
# =============================================================================

def add_passenger(flight_passengers, passenger_id, name, seat, class_type):
    """اضافه کردن مسافر جدید به پرواز"""
    flight_passengers[passenger_id] = {
        "نام": name,
        "صندلی": seat,
        "کلاس": class_type,
        "وضعیت": "تایید شده"
    }

def remove_passenger(flight_passengers, passenger_id):
    """حذف مسافر از پرواز"""
    if passenger_id in flight_passengers:
        removed = flight_passengers.pop(passenger_id)
        return f"مسافر {removed['نام']} حذف شد"
    return "مسافر یافت نشد"

def get_passenger_list(flight_passengers):
    """دریافت لیست مسافران"""
    if not flight_passengers:
        return "هیچ مسافری ثبت نشده است"
    
    result = "لیست مسافران:\n"
    for pid, info in flight_passengers.items():
        result += f"  {pid}: {info['نام']} - صندلی {info['صندلی']} - کلاس {info['کلاس']}\n"
    return result

# تست توابع
flight_ir123_passengers = {}

# اضافه کردن مسافران
add_passenger(flight_ir123_passengers, "P001", "احمد محمدی", "12A", "اقتصادی")
add_passenger(flight_ir123_passengers, "P002", "فاطمه احمدی", "15B", "تجاری")
add_passenger(flight_ir123_passengers, "P003", "علی رضایی", "8C", "اقتصادی")

print(get_passenger_list(flight_ir123_passengers))

# حذف مسافر
result = remove_passenger(flight_ir123_passengers, "P002")
print(result)
print(get_passenger_list(flight_ir123_passengers))

# =============================================================================
# 10. تحلیل داده‌های پرواز
# =============================================================================

def analyze_flight_data(flights_data):
    """تحلیل داده‌های پروازها"""
    total_passengers = sum(flight["مسافران"] for flight in flights_data.values())
    avg_passengers = total_passengers / len(flights_data)
    
    # پیدا کردن پرجمعیت‌ترین پرواز
    busiest_flight = max(flights_data.items(), key=lambda x: x[1]["مسافران"])
    
    # محاسبه درآمد تخمینی (فرض: هر مسافر 500 هزار تومان)
    revenue_per_passenger = 500000
    total_revenue = total_passengers * revenue_per_passenger
    
    return {
        "تعداد پروازها": len(flights_data),
        "کل مسافران": total_passengers,
        "میانگین مسافران": round(avg_passengers, 1),
        "پرجمعیت‌ترین پرواز": f"{busiest_flight[0]} با {busiest_flight[1]['مسافران']} مسافر",
        "درآمد تخمینی": f"{total_revenue:,} تومان"
    }

# تحلیل داده‌های موجود
analysis = analyze_flight_data(flight_details)
print("\nتحلیل داده‌های پرواز:")
for key, value in analysis.items():
    print(f"{key}: {value}")

# =============================================================================
# 11. کار با مجموعه‌ها (Sets)
# =============================================================================

# تعریف مجموعه‌ها
domestic_airports = {"تهران", "مشهد", "اصفهان", "شیراز"}
international_airports = {"تهران", "استانبول", "دبی", "فرانکفورت"}

print("فرودگاه‌های داخلی:", domestic_airports)
print("فرودگاه‌های بین‌المللی:", international_airports)

# عملیات مجموعه‌ها
all_airports = domestic_airports.union(international_airports)
common_airports = domestic_airports.intersection(international_airports)
domestic_only = domestic_airports - international_airports

print("همه فرودگاه‌ها:", all_airports)
print("فرودگاه‌های مشترک:", common_airports)
print("فقط فرودگاه‌های داخلی:", domestic_only)

# =============================================================================
# 12. مثال پیشرفته: سیستم رزرو پرواز
# =============================================================================

class FlightBookingSystem:
    def __init__(self):
        self.flights = {}
        self.bookings = {}
        self.passengers = {}
    
    def add_flight(self, flight_id, origin, destination, departure_time, capacity):
        """اضافه کردن پرواز جدید"""
        self.flights[flight_id] = {
            "مبدا": origin,
            "مقصد": destination,
            "زمان خروج": departure_time,
            "ظرفیت": capacity,
            "مسافران": []
        }
    
    def book_flight(self, passenger_id, name, flight_id, seat):
        """رزرو پرواز"""
        if flight_id not in self.flights:
            return "پرواز یافت نشد"
        
        if len(self.flights[flight_id]["مسافران"]) >= self.flights[flight_id]["ظرفیت"]:
            return "پرواز تکمیل است"
        
        booking_id = f"B{len(self.bookings) + 1:03d}"
        self.bookings[booking_id] = {
            "مسافر": passenger_id,
            "پرواز": flight_id,
            "صندلی": seat
        }
        
        self.passengers[passenger_id] = name
        self.flights[flight_id]["مسافران"].append(passenger_id)
        
        return f"رزرو موفق - کد رزرو: {booking_id}"
    
    def get_flight_status(self, flight_id):
        """وضعیت پرواز"""
        if flight_id not in self.flights:
            return "پرواز یافت نشد"
        
        flight = self.flights[flight_id]
        booked = len(flight["مسافران"])
        available = flight["ظرفیت"] - booked
        
        return {
            "پرواز": flight_id,
            "مسیر": f"{flight['مبدا']} - {flight['مقصد']}",
            "رزرو شده": booked,
            "خالی": available,
            "درصد اشغال": f"{(booked/flight['ظرفیت']*100):.1f}%"
        }

# تست سیستم رزرو
booking_system = FlightBookingSystem()

# اضافه کردن پروازها
booking_system.add_flight("IR123", "تهران", "مشهد", "08:00", 180)
booking_system.add_flight("IR456", "تهران", "اصفهان", "14:00", 150)

# رزرو پروازها
print(booking_system.book_flight("P001", "احمد محمدی", "IR123", "12A"))
print(booking_system.book_flight("P002", "فاطمه احمدی", "IR123", "15B"))
print(booking_system.book_flight("P003", "علی رضایی", "IR456", "8C"))

# بررسی وضعیت پروازها
print("\nوضعیت پروازها:")
for flight_id in ["IR123", "IR456"]:
    status = booking_system.get_flight_status(flight_id)
    for key, value in status.items():
        print(f"  {key}: {value}")
    print()

print("="*60)
print("آموزش کار با لیست‌ها و دیکشنری‌ها تکمیل شد!")
print("="*60)
