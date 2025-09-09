# -*- coding: utf-8 -*-
"""
آموزش توابع پیشرفته و ماژول‌ها در پایتون
مثال‌های کاربردی برای سیستم‌های هواپیمایی
"""

import math
import random
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple

# =============================================================================
# 1. توابع پایه و پارامترها
# =============================================================================

def calculate_flight_distance(origin_lat, origin_lon, dest_lat, dest_lon):
    """محاسبه فاصله بین دو فرودگاه با استفاده از فرمول هاوورسین"""
    # تبدیل درجه به رادیان
    lat1, lon1, lat2, lon2 = map(math.radians, [origin_lat, origin_lon, dest_lat, dest_lon])
    
    # فرمول هاوورسین
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    # شعاع زمین در کیلومتر
    r = 6371
    return round(c * r, 2)

def calculate_fuel_consumption(distance, aircraft_type="B737"):
    """محاسبه مصرف سوخت بر اساس فاصله و نوع هواپیما"""
    fuel_rates = {
        "B737": 2.5,  # لیتر در کیلومتر
        "A320": 2.3,
        "B777": 4.2,
        "A330": 3.8
    }
    
    base_consumption = distance * fuel_rates.get(aircraft_type, 2.5)
    # اضافه کردن 10% برای احتیاط
    total_fuel = base_consumption * 1.1
    return round(total_fuel, 2)

# تست توابع
tehran_coords = (35.6892, 51.3890)
mashhad_coords = (36.2605, 59.6168)

distance = calculate_flight_distance(*tehran_coords, *mashhad_coords)
fuel_needed = calculate_fuel_consumption(distance, "B737")

print(f"فاصله تهران-مشهد: {distance} کیلومتر")
print(f"سوخت مورد نیاز: {fuel_needed} لیتر")

# =============================================================================
# 2. توابع با پارامترهای پیش‌فرض و متغیر
# =============================================================================

def create_flight_schedule(flight_number, origin, destination, 
                          departure_time="08:00", aircraft="B737", 
                          *additional_stops, **extra_info):
    """ایجاد برنامه پرواز با پارامترهای اختیاری"""
    
    schedule = {
        "شماره پرواز": flight_number,
        "مبدا": origin,
        "مقصد": destination,
        "زمان خروج": departure_time,
        "هواپیما": aircraft
    }
    
    if additional_stops:
        schedule["توقف‌های اضافی"] = list(additional_stops)
    
    if extra_info:
        schedule["اطلاعات اضافی"] = extra_info
    
    return schedule

# تست تابع با پارامترهای مختلف
schedule1 = create_flight_schedule("IR123", "تهران", "مشهد")
schedule2 = create_flight_schedule("IR456", "تهران", "دبی", "14:00", "B777", 
                                  "استانبول", "آتن", 
                                  crew_count=8, meal_service=True)

print("برنامه ساده:", schedule1)
print("برنامه پیچیده:", schedule2)

# =============================================================================
# 3. توابع بازگشتی (Recursive Functions)
# =============================================================================

def calculate_flight_path_cost(route, base_cost=1000):
    """محاسبه هزینه کل مسیر با استفاده از بازگشت"""
    if not route:
        return 0
    
    if len(route) == 1:
        return base_cost
    
    # هزینه بین دو شهر متوالی
    segment_cost = base_cost + (len(route) - 1) * 200
    return segment_cost + calculate_flight_path_cost(route[1:], base_cost)

def find_optimal_route(routes, current_route=None, best_route=None, best_cost=float('inf')):
    """پیدا کردن بهینه‌ترین مسیر با استفاده از بازگشت"""
    if current_route is None:
        current_route = []
    
    if best_route is None:
        best_route = []
    
    if not routes:
        current_cost = calculate_flight_path_cost(current_route)
        if current_cost < best_cost:
            return current_route.copy(), current_cost
        return best_route, best_cost
    
    for i, city in enumerate(routes):
        new_route = current_route + [city]
        remaining_routes = routes[:i] + routes[i+1:]
        
        best_route, best_cost = find_optimal_route(
            remaining_routes, new_route, best_route, best_cost
        )
    
    return best_route, best_cost

# تست توابع بازگشتی
test_routes = ["تهران", "مشهد", "اصفهان", "شیراز"]
optimal_route, optimal_cost = find_optimal_route(test_routes)
print(f"بهینه‌ترین مسیر: {optimal_route}")
print(f"هزینه بهینه: {optimal_cost}")

# =============================================================================
# 4. توابع لامبدا و توابع مرتبه بالا
# =============================================================================

# توابع لامبدا برای محاسبات سریع
calculate_tax = lambda price: price * 0.09  # 9% مالیات
calculate_discount = lambda price, discount: price * (1 - discount/100)
calculate_total = lambda base_price: base_price + calculate_tax(base_price)

# توابع مرتبه بالا
def apply_pricing_rules(passengers, rule_func):
    """اعمال قوانین قیمت‌گذاری به لیست مسافران"""
    return [rule_func(passenger) for passenger in passengers]

def premium_pricing(passenger):
    """قیمت‌گذاری برای مسافران پریمیوم"""
    base_price = 500000
    if passenger.get("class") == "تجاری":
        return base_price * 1.5
    elif passenger.get("class") == "اول":
        return base_price * 2.0
    return base_price

def seasonal_pricing(passenger):
    """قیمت‌گذاری فصلی"""
    base_price = 500000
    season_multiplier = {
        "بهار": 1.0,
        "تابستان": 1.3,
        "پاییز": 0.9,
        "زمستان": 1.1
    }
    season = passenger.get("season", "بهار")
    return base_price * season_multiplier.get(season, 1.0)

# تست توابع مرتبه بالا
passengers_data = [
    {"name": "احمد", "class": "اقتصادی", "season": "تابستان"},
    {"name": "فاطمه", "class": "تجاری", "season": "بهار"},
    {"name": "علی", "class": "اول", "season": "زمستان"}
]

premium_prices = apply_pricing_rules(passengers_data, premium_pricing)
seasonal_prices = apply_pricing_rules(passengers_data, seasonal_pricing)

print("قیمت‌های پریمیوم:", premium_prices)
print("قیمت‌های فصلی:", seasonal_prices)

# =============================================================================
# 5. Decorators (دکوراتورها)
# =============================================================================

def timing_decorator(func):
    """دکوراتور برای اندازه‌گیری زمان اجرا"""
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        result = func(*args, **kwargs)
        end_time = datetime.now()
        execution_time = (end_time - start_time).total_seconds()
        print(f"زمان اجرای {func.__name__}: {execution_time:.4f} ثانیه")
        return result
    return wrapper

def validation_decorator(required_fields):
    """دکوراتور برای اعتبارسنجی ورودی"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # بررسی وجود فیلدهای مورد نیاز
            for field in required_fields:
                if field not in kwargs and field not in str(args):
                    raise ValueError(f"فیلد {field} الزامی است")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@timing_decorator
def process_passenger_data(passengers):
    """پردازش داده‌های مسافران"""
    processed = []
    for passenger in passengers:
        processed.append({
            "name": passenger["name"].upper(),
            "age": passenger["age"],
            "category": "adult" if passenger["age"] >= 18 else "child"
        })
    return processed

@validation_decorator(["flight_number", "origin", "destination"])
def create_flight(flight_number, origin, destination, **kwargs):
    """ایجاد پرواز جدید"""
    return {
        "flight_number": flight_number,
        "origin": origin,
        "destination": destination,
        **kwargs
    }

# تست دکوراتورها
test_passengers = [
    {"name": "احمد", "age": 25},
    {"name": "فاطمه", "age": 15},
    {"name": "علی", "age": 30}
]

processed = process_passenger_data(test_passengers)
print("مسافران پردازش شده:", processed)

try:
    flight = create_flight("IR123", "تهران", "مشهد", aircraft="B737")
    print("پرواز ایجاد شده:", flight)
except ValueError as e:
    print("خطا:", e)

# =============================================================================
# 6. کلاس‌ها و متدها
# =============================================================================

class Aircraft:
    """کلاس هواپیما"""
    
    def __init__(self, model, capacity, fuel_capacity, current_fuel=0):
        self.model = model
        self.capacity = capacity
        self.fuel_capacity = fuel_capacity
        self.current_fuel = current_fuel
        self.flight_hours = 0
    
    def refuel(self, amount):
        """سوخت‌گیری"""
        if self.current_fuel + amount <= self.fuel_capacity:
            self.current_fuel += amount
            return f"سوخت اضافه شد. سطح فعلی: {self.current_fuel} لیتر"
        else:
            return "ظرفیت سوخت کافی نیست"
    
    def fly(self, distance, fuel_per_km=2.5):
        """پرواز"""
        required_fuel = distance * fuel_per_km
        if self.current_fuel >= required_fuel:
            self.current_fuel -= required_fuel
            self.flight_hours += distance / 800  # فرض: سرعت 800 کیلومتر در ساعت
            return f"پرواز موفق. سوخت باقی‌مانده: {self.current_fuel} لیتر"
        else:
            return "سوخت کافی نیست"
    
    def get_status(self):
        """وضعیت هواپیما"""
        fuel_percentage = (self.current_fuel / self.fuel_capacity) * 100
        return {
            "مدل": self.model,
            "ظرفیت": self.capacity,
            "سوخت": f"{fuel_percentage:.1f}%",
            "ساعات پرواز": f"{self.flight_hours:.1f}"
        }

class Flight:
    """کلاس پرواز"""
    
    def __init__(self, flight_number, aircraft, origin, destination, departure_time):
        self.flight_number = flight_number
        self.aircraft = aircraft
        self.origin = origin
        self.destination = destination
        self.departure_time = departure_time
        self.passengers = []
        self.status = "برنامه‌ریزی شده"
    
    def add_passenger(self, passenger):
        """اضافه کردن مسافر"""
        if len(self.passengers) < self.aircraft.capacity:
            self.passengers.append(passenger)
            return f"مسافر {passenger['name']} اضافه شد"
        else:
            return "ظرفیت پرواز تکمیل است"
    
    def calculate_revenue(self, base_ticket_price=500000):
        """محاسبه درآمد"""
        return len(self.passengers) * base_ticket_price
    
    def get_flight_info(self):
        """اطلاعات پرواز"""
        return {
            "شماره پرواز": self.flight_number,
            "مسیر": f"{self.origin} - {self.destination}",
            "زمان خروج": self.departure_time,
            "تعداد مسافران": len(self.passengers),
            "ظرفیت": self.aircraft.capacity,
            "وضعیت": self.status,
            "درآمد": f"{self.calculate_revenue():,} تومان"
        }

# تست کلاس‌ها
aircraft1 = Aircraft("B737", 180, 20000, 15000)
flight1 = Flight("IR123", aircraft1, "تهران", "مشهد", "08:00")

# اضافه کردن مسافران
passengers = [
    {"name": "احمد محمدی", "seat": "12A"},
    {"name": "فاطمه احمدی", "seat": "15B"},
    {"name": "علی رضایی", "seat": "8C"}
]

for passenger in passengers:
    result = flight1.add_passenger(passenger)
    print(result)

print("\nاطلاعات پرواز:")
for key, value in flight1.get_flight_info().items():
    print(f"{key}: {value}")

print("\nوضعیت هواپیما:")
for key, value in aircraft1.get_status().items():
    print(f"{key}: {value}")

# =============================================================================
# 7. ماژول‌ها و Import
# =============================================================================

# شبیه‌سازی import ماژول‌های خارجی
class AirlineDatabase:
    """شبیه‌سازی پایگاه داده هواپیمایی"""
    
    @staticmethod
    def get_flight_by_number(flight_number):
        """دریافت پرواز بر اساس شماره"""
        flights = {
            "IR123": {"origin": "تهران", "destination": "مشهد", "status": "تایید شده"},
            "IR456": {"origin": "تهران", "destination": "اصفهان", "status": "تاخیر"},
            "IR789": {"origin": "مشهد", "destination": "تهران", "status": "لغو شده"}
        }
        return flights.get(flight_number, None)
    
    @staticmethod
    def get_passenger_by_id(passenger_id):
        """دریافت مسافر بر اساس شناسه"""
        passengers = {
            "P001": {"name": "احمد محمدی", "national_id": "1234567890"},
            "P002": {"name": "فاطمه احمدی", "national_id": "0987654321"},
            "P003": {"name": "علی رضایی", "national_id": "1122334455"}
        }
        return passengers.get(passenger_id, None)

def search_flights(origin, destination, date=None):
    """جستجوی پروازها"""
    # شبیه‌سازی جستجو در پایگاه داده
    available_flights = [
        {"flight_number": "IR123", "origin": origin, "destination": destination, 
         "departure": "08:00", "arrival": "09:30", "price": 500000},
        {"flight_number": "IR456", "origin": origin, "destination": destination,
         "departure": "14:00", "arrival": "15:30", "price": 450000}
    ]
    return available_flights

# تست توابع ماژول
flight_info = AirlineDatabase.get_flight_by_number("IR123")
print(f"\nاطلاعات پرواز IR123: {flight_info}")

passenger_info = AirlineDatabase.get_passenger_by_id("P001")
print(f"اطلاعات مسافر P001: {passenger_info}")

search_results = search_flights("تهران", "مشهد")
print(f"نتایج جستجو: {search_results}")

# =============================================================================
# 8. مدیریت خطا و Exception Handling
# =============================================================================

class FlightError(Exception):
    """خطای سفارشی برای پروازها"""
    pass

class InsufficientFuelError(FlightError):
    """خطای سوخت ناکافی"""
    pass

class OverCapacityError(FlightError):
    """خطای ظرفیت بیش از حد"""
    pass

def safe_flight_operation(operation_func, *args, **kwargs):
    """اجرای ایمن عملیات پرواز"""
    try:
        return operation_func(*args, **kwargs)
    except InsufficientFuelError as e:
        return f"خطای سوخت: {e}"
    except OverCapacityError as e:
        return f"خطای ظرفیت: {e}"
    except Exception as e:
        return f"خطای غیرمنتظره: {e}"

def check_flight_requirements(aircraft, passengers_count, distance):
    """بررسی الزامات پرواز"""
    if passengers_count > aircraft.capacity:
        raise OverCapacityError(f"تعداد مسافران ({passengers_count}) بیش از ظرفیت ({aircraft.capacity}) است")
    
    required_fuel = distance * 2.5
    if aircraft.current_fuel < required_fuel:
        raise InsufficientFuelError(f"سوخت کافی نیست. مورد نیاز: {required_fuel} لیتر")

# تست مدیریت خطا
aircraft2 = Aircraft("A320", 150, 18000, 5000)
try:
    check_flight_requirements(aircraft2, 200, 1000)  # باید خطای ظرفیت بدهد
except Exception as e:
    print(f"خطا شناسایی شد: {e}")

# =============================================================================
# 9. مثال کاربردی: سیستم مدیریت پرواز
# =============================================================================

class FlightManagementSystem:
    """سیستم مدیریت پروازها"""
    
    def __init__(self):
        self.aircrafts = {}
        self.flights = {}
        self.passengers = {}
    
    def add_aircraft(self, aircraft_id, model, capacity, fuel_capacity):
        """اضافه کردن هواپیما"""
        self.aircrafts[aircraft_id] = Aircraft(model, capacity, fuel_capacity)
        return f"هواپیما {aircraft_id} اضافه شد"
    
    def schedule_flight(self, flight_number, aircraft_id, origin, destination, departure_time):
        """برنامه‌ریزی پرواز"""
        if aircraft_id not in self.aircrafts:
            return "هواپیما یافت نشد"
        
        aircraft = self.aircrafts[aircraft_id]
        self.flights[flight_number] = Flight(flight_number, aircraft, origin, destination, departure_time)
        return f"پرواز {flight_number} برنامه‌ریزی شد"
    
    def book_passenger(self, flight_number, passenger_id, name, seat):
        """رزرو مسافر"""
        if flight_number not in self.flights:
            return "پرواز یافت نشد"
        
        flight = self.flights[flight_number]
        passenger = {"name": name, "seat": seat}
        result = flight.add_passenger(passenger)
        
        if "اضافه شد" in result:
            self.passengers[passenger_id] = passenger
        
        return result
    
    def get_system_status(self):
        """وضعیت کلی سیستم"""
        total_aircrafts = len(self.aircrafts)
        total_flights = len(self.flights)
        total_passengers = sum(len(flight.passengers) for flight in self.flights.values())
        
        return {
            "تعداد هواپیماها": total_aircrafts,
            "تعداد پروازها": total_flights,
            "کل مسافران": total_passengers,
            "هواپیماهای موجود": list(self.aircrafts.keys()),
            "پروازهای فعال": list(self.flights.keys())
        }

# تست سیستم مدیریت
fms = FlightManagementSystem()

# اضافه کردن هواپیماها
print(fms.add_aircraft("A001", "B737", 180, 20000))
print(fms.add_aircraft("A002", "A320", 150, 18000))

# برنامه‌ریزی پروازها
print(fms.schedule_flight("IR123", "A001", "تهران", "مشهد", "08:00"))
print(fms.schedule_flight("IR456", "A002", "تهران", "اصفهان", "14:00"))

# رزرو مسافران
print(fms.book_passenger("IR123", "P001", "احمد محمدی", "12A"))
print(fms.book_passenger("IR123", "P002", "فاطمه احمدی", "15B"))
print(fms.book_passenger("IR456", "P003", "علی رضایی", "8C"))

# وضعیت سیستم
print("\nوضعیت سیستم:")
for key, value in fms.get_system_status().items():
    print(f"{key}: {value}")

print("\n" + "="*60)
print("آموزش توابع پیشرفته و ماژول‌ها تکمیل شد!")
print("="*60)
