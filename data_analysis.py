# -*- coding: utf-8 -*-
"""
آموزش تحلیل داده‌ها با Pandas در پایتون
مثال‌های کاربردی برای تحلیل داده‌های هواپیمایی
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# 1. اصول اولیه Pandas
# =============================================================================

def create_sample_airline_data():
    """ایجاد داده‌های نمونه هواپیمایی"""
    
    # داده‌های مسافران
    passengers_data = {
        'passenger_id': ['P001', 'P002', 'P003', 'P004', 'P005', 'P006', 'P007', 'P008', 'P009', 'P010'],
        'name': ['احمد محمدی', 'فاطمه احمدی', 'علی رضایی', 'زهرا کریمی', 'محمد حسینی', 
                'نرگس صادقی', 'حسن رضایی', 'مریم احمدی', 'رضا محمدی', 'سارا کریمی'],
        'age': [25, 34, 45, 28, 67, 23, 41, 55, 32, 29],
        'gender': ['مرد', 'زن', 'مرد', 'زن', 'مرد', 'زن', 'مرد', 'زن', 'مرد', 'زن'],
        'nationality': ['ایرانی', 'ایرانی', 'ایرانی', 'ایرانی', 'ایرانی', 
                       'ایرانی', 'ایرانی', 'ایرانی', 'ایرانی', 'ایرانی'],
        'class': ['اقتصادی', 'تجاری', 'اقتصادی', 'اقتصادی', 'اول', 
                 'اقتصادی', 'تجاری', 'اقتصادی', 'اقتصادی', 'تجاری'],
        'frequent_flyer': [False, True, False, True, True, False, True, False, False, True]
    }
    
    # داده‌های پروازها
    flights_data = {
        'flight_id': ['F001', 'F002', 'F003', 'F004', 'F005', 'F006', 'F007', 'F008', 'F009', 'F010'],
        'flight_number': ['IR123', 'IR456', 'IR789', 'IR101', 'IR202', 'IR303', 'IR404', 'IR505', 'IR606', 'IR707'],
        'origin': ['تهران', 'تهران', 'مشهد', 'تهران', 'اصفهان', 'تهران', 'شیراز', 'تهران', 'مشهد', 'تهران'],
        'destination': ['مشهد', 'اصفهان', 'تهران', 'شیراز', 'تهران', 'دبی', 'تهران', 'استانبول', 'تهران', 'فرانکفورت'],
        'departure_time': ['08:00', '14:00', '16:00', '10:30', '12:00', '20:00', '18:30', '22:00', '06:00', '23:30'],
        'arrival_time': ['09:30', '15:15', '17:30', '12:15', '13:15', '23:30', '20:00', '01:30', '07:30', '06:45'],
        'aircraft_type': ['B737', 'A320', 'B737', 'A320', 'B737', 'B777', 'A320', 'A330', 'B737', 'B777'],
        'capacity': [180, 150, 180, 150, 180, 300, 150, 250, 180, 300],
        'passengers_count': [165, 142, 178, 148, 172, 285, 145, 230, 175, 290],
        'delay_minutes': [5, 0, 15, 0, 0, 30, 10, 0, 0, 45],
        'weather_condition': ['آفتابی', 'ابری', 'بارانی', 'آفتابی', 'ابری', 'آفتابی', 'بارانی', 'ابری', 'آفتابی', 'بارانی']
    }
    
    # داده‌های رزروها
    bookings_data = {
        'booking_id': ['B001', 'B002', 'B003', 'B004', 'B005', 'B006', 'B007', 'B008', 'B009', 'B010'],
        'passenger_id': ['P001', 'P002', 'P003', 'P004', 'P005', 'P006', 'P007', 'P008', 'P009', 'P010'],
        'flight_id': ['F001', 'F001', 'F002', 'F002', 'F003', 'F003', 'F004', 'F004', 'F005', 'F005'],
        'seat_number': ['12A', '15B', '8C', '22D', '3A', '18F', '5B', '25C', '11A', '14D'],
        'booking_date': ['2024-01-10', '2024-01-11', '2024-01-12', '2024-01-13', '2024-01-14', 
                        '2024-01-15', '2024-01-16', '2024-01-17', '2024-01-18', '2024-01-19'],
        'ticket_price': [500000, 750000, 500000, 500000, 1200000, 500000, 750000, 500000, 500000, 750000],
        'payment_method': ['کارت', 'نقد', 'کارت', 'کارت', 'کارت', 'نقد', 'کارت', 'کارت', 'نقد', 'کارت']
    }
    
    return passengers_data, flights_data, bookings_data

# ایجاد DataFrame ها
passengers_data, flights_data, bookings_data = create_sample_airline_data()

df_passengers = pd.DataFrame(passengers_data)
df_flights = pd.DataFrame(flights_data)
df_bookings = pd.DataFrame(bookings_data)

print("داده‌های مسافران:")
print(df_passengers.head())
print(f"\nابعاد DataFrame مسافران: {df_passengers.shape}")

print("\nداده‌های پروازها:")
print(df_flights.head())
print(f"\nابعاد DataFrame پروازها: {df_flights.shape}")

print("\nداده‌های رزروها:")
print(df_bookings.head())
print(f"\nابعاد DataFrame رزروها: {df_bookings.shape}")

# =============================================================================
# 2. بررسی و پاکسازی داده‌ها
# =============================================================================

def analyze_data_quality(df, df_name):
    """تحلیل کیفیت داده‌ها"""
    print(f"\nتحلیل کیفیت داده‌های {df_name}:")
    print("="*50)
    
    # اطلاعات کلی
    print(f"تعداد ردیف‌ها: {len(df)}")
    print(f"تعداد ستون‌ها: {len(df.columns)}")
    
    # بررسی مقادیر خالی
    print("\nمقادیر خالی:")
    missing_data = df.isnull().sum()
    for col, missing_count in missing_data.items():
        if missing_count > 0:
            print(f"  {col}: {missing_count} ({missing_count/len(df)*100:.1f}%)")
    
    # انواع داده‌ها
    print("\nانواع داده‌ها:")
    print(df.dtypes)
    
    # آمار توصیفی
    print("\nآمار توصیفی:")
    print(df.describe())

# تحلیل کیفیت داده‌ها
analyze_data_quality(df_passengers, "مسافران")
analyze_data_quality(df_flights, "پروازها")
analyze_data_quality(df_bookings, "رزروها")

# =============================================================================
# 3. عملیات پایه روی DataFrame ها
# =============================================================================

# انتخاب ستون‌ها
print("\nانتخاب ستون‌های خاص:")
passenger_names = df_passengers[['passenger_id', 'name', 'age']]
print(passenger_names.head())

# فیلتر کردن داده‌ها
print("\nمسافران بالای 30 سال:")
adult_passengers = df_passengers[df_passengers['age'] > 30]
print(adult_passengers[['name', 'age', 'class']])

# فیلتر پیچیده
print("\nمسافران زن در کلاس تجاری:")
business_women = df_passengers[(df_passengers['gender'] == 'زن') & (df_passengers['class'] == 'تجاری')]
print(business_women[['name', 'age', 'class']])

# مرتب‌سازی
print("\nمسافران مرتب شده بر اساس سن:")
sorted_passengers = df_passengers.sort_values('age', ascending=False)
print(sorted_passengers[['name', 'age', 'class']].head())

# =============================================================================
# 4. گروه‌بندی و تجمیع داده‌ها
# =============================================================================

# گروه‌بندی بر اساس کلاس پرواز
print("\nتعداد مسافران در هر کلاس:")
class_counts = df_passengers.groupby('class').size()
print(class_counts)

# آمار سنی بر اساس جنسیت
print("\nمیانگین سن بر اساس جنسیت:")
age_by_gender = df_passengers.groupby('gender')['age'].agg(['mean', 'min', 'max', 'count'])
print(age_by_gender)

# تحلیل پروازها
print("\nآمار پروازها بر اساس نوع هواپیما:")
aircraft_stats = df_flights.groupby('aircraft_type').agg({
    'passengers_count': ['mean', 'sum'],
    'delay_minutes': 'mean',
    'flight_id': 'count'
}).round(2)
print(aircraft_stats)

# =============================================================================
# 5. ادغام DataFrame ها
# =============================================================================

# ادغام داده‌های مسافران و رزروها
print("\nادغام داده‌های مسافران و رزروها:")
passenger_bookings = pd.merge(df_passengers, df_bookings, on='passenger_id', how='inner')
print(passenger_bookings[['name', 'age', 'class', 'flight_id', 'ticket_price']].head())

# ادغام کامل با پروازها
print("\nادغام کامل داده‌ها:")
full_data = pd.merge(passenger_bookings, df_flights, on='flight_id', how='inner')
print(f"ابعاد داده‌های ادغام شده: {full_data.shape}")
print(full_data[['name', 'origin', 'destination', 'ticket_price', 'aircraft_type']].head())

# =============================================================================
# 6. محاسبات پیشرفته
# =============================================================================

# محاسبه درآمد کل
print("\nمحاسبه درآمد:")
total_revenue = df_bookings['ticket_price'].sum()
avg_ticket_price = df_bookings['ticket_price'].mean()
print(f"درآمد کل: {total_revenue:,} تومان")
print(f"میانگین قیمت بلیط: {avg_ticket_price:,.0f} تومان")

# محاسبه نرخ اشغال پروازها
df_flights['occupancy_rate'] = (df_flights['passengers_count'] / df_flights['capacity'] * 100).round(2)
print("\nنرخ اشغال پروازها:")
print(df_flights[['flight_number', 'origin', 'destination', 'passengers_count', 'capacity', 'occupancy_rate']])

# محاسبه تأخیر پروازها
df_flights['delay_category'] = pd.cut(df_flights['delay_minutes'], 
                                     bins=[-1, 0, 15, 60, float('inf')], 
                                     labels=['بدون تأخیر', 'تأخیر کم', 'تأخیر متوسط', 'تأخیر زیاد'])
print("\nدسته‌بندی تأخیرها:")
delay_counts = df_flights['delay_category'].value_counts()
print(delay_counts)

# =============================================================================
# 7. تحلیل زمانی
# =============================================================================

# تبدیل تاریخ رزرو به datetime
df_bookings['booking_date'] = pd.to_datetime(df_bookings['booking_date'])
df_bookings['booking_month'] = df_bookings['booking_date'].dt.month
df_bookings['booking_day'] = df_bookings['booking_date'].dt.day_name()

print("\nرزروها بر اساس ماه:")
monthly_bookings = df_bookings.groupby('booking_month').size()
print(monthly_bookings)

print("\nرزروها بر اساس روز هفته:")
daily_bookings = df_bookings.groupby('booking_day').size()
print(daily_bookings)

# =============================================================================
# 8. تحلیل همبستگی و روابط
# =============================================================================

# محاسبه همبستگی بین متغیرهای عددی
numeric_columns = df_flights.select_dtypes(include=[np.number]).columns
correlation_matrix = df_flights[numeric_columns].corr()
print("\nماتریس همبستگی:")
print(correlation_matrix)

# تحلیل تأثیر شرایط آب و هوایی بر تأخیر
print("\nتأثیر شرایط آب و هوایی بر تأخیر:")
weather_delay = df_flights.groupby('weather_condition')['delay_minutes'].agg(['mean', 'count']).round(2)
print(weather_delay)

# =============================================================================
# 9. مثال کاربردی: تحلیل عملکرد هواپیمایی
# =============================================================================

class AirlineAnalytics:
    """کلاس تحلیل عملکرد هواپیمایی"""
    
    def __init__(self, passengers_df, flights_df, bookings_df):
        self.passengers = passengers_df
        self.flights = flights_df
        self.bookings = bookings_df
        self.full_data = None
    
    def prepare_data(self):
        """آماده‌سازی داده‌ها برای تحلیل"""
        # ادغام تمام داده‌ها
        passenger_bookings = pd.merge(self.passengers, self.bookings, on='passenger_id')
        self.full_data = pd.merge(passenger_bookings, self.flights, on='flight_id')
        
        # محاسبه متغیرهای جدید
        self.full_data['revenue_per_flight'] = self.full_data['ticket_price']
        self.full_data['occupancy_rate'] = (self.full_data['passengers_count'] / self.full_data['capacity'] * 100)
        
        return self.full_data
    
    def analyze_customer_segments(self):
        """تحلیل بخش‌بندی مشتریان"""
        if self.full_data is None:
            self.prepare_data()
        
        # تحلیل بر اساس کلاس پرواز
        class_analysis = self.full_data.groupby('class').agg({
            'ticket_price': ['mean', 'sum', 'count'],
            'age': 'mean',
            'frequent_flyer': 'sum'
        }).round(2)
        
        return class_analysis
    
    def analyze_route_performance(self):
        """تحلیل عملکرد مسیرها"""
        if self.full_data is None:
            self.prepare_data()
        
        route_analysis = self.full_data.groupby(['origin', 'destination']).agg({
            'flight_id': 'count',
            'passengers_count': 'mean',
            'occupancy_rate': 'mean',
            'delay_minutes': 'mean',
            'ticket_price': 'mean'
        }).round(2)
        
        return route_analysis
    
    def analyze_aircraft_efficiency(self):
        """تحلیل کارایی هواپیماها"""
        if self.full_data is None:
            self.prepare_data()
        
        aircraft_analysis = self.full_data.groupby('aircraft_type').agg({
            'flight_id': 'count',
            'passengers_count': 'mean',
            'occupancy_rate': 'mean',
            'delay_minutes': 'mean',
            'capacity': 'mean'
        }).round(2)
        
        return aircraft_analysis
    
    def generate_insights(self):
        """تولید بینش‌های کلیدی"""
        if self.full_data is None:
            self.prepare_data()
        
        insights = {}
        
        # درآمد کل
        insights['total_revenue'] = self.full_data['ticket_price'].sum()
        
        # میانگین قیمت بلیط
        insights['avg_ticket_price'] = self.full_data['ticket_price'].mean()
        
        # نرخ اشغال کلی
        insights['overall_occupancy'] = self.full_data['occupancy_rate'].mean()
        
        # تأخیر متوسط
        insights['avg_delay'] = self.full_data['delay_minutes'].mean()
        
        # محبوب‌ترین مسیر
        popular_route = self.full_data.groupby(['origin', 'destination']).size().idxmax()
        insights['popular_route'] = f"{popular_route[0]} - {popular_route[1]}"
        
        # بهترین هواپیما از نظر اشغال
        best_aircraft = self.full_data.groupby('aircraft_type')['occupancy_rate'].mean().idxmax()
        insights['best_aircraft'] = best_aircraft
        
        return insights

# تست کلاس تحلیل
analytics = AirlineAnalytics(df_passengers, df_flights, df_bookings)

# آماده‌سازی داده‌ها
full_data = analytics.prepare_data()
print(f"\nداده‌های کامل آماده شد. ابعاد: {full_data.shape}")

# تحلیل بخش‌بندی مشتریان
print("\nتحلیل بخش‌بندی مشتریان:")
customer_segments = analytics.analyze_customer_segments()
print(customer_segments)

# تحلیل عملکرد مسیرها
print("\nتحلیل عملکرد مسیرها:")
route_performance = analytics.analyze_route_performance()
print(route_performance)

# تحلیل کارایی هواپیماها
print("\nتحلیل کارایی هواپیماها:")
aircraft_efficiency = analytics.analyze_aircraft_efficiency()
print(aircraft_efficiency)

# تولید بینش‌های کلیدی
print("\nبینش‌های کلیدی:")
insights = analytics.generate_insights()
for key, value in insights.items():
    if isinstance(value, (int, float)):
        if 'revenue' in key or 'price' in key:
            print(f"{key}: {value:,.0f} تومان")
        else:
            print(f"{key}: {value:.2f}")
    else:
        print(f"{key}: {value}")

# =============================================================================
# 10. ذخیره و صادرات نتایج
# =============================================================================

def save_analysis_results(analytics, output_dir="airline_analysis_results"):
    """ذخیره نتایج تحلیل"""
    import os
    os.makedirs(output_dir, exist_ok=True)
    
    # ذخیره داده‌های کامل
    analytics.full_data.to_csv(f"{output_dir}/full_airline_data.csv", index=False, encoding='utf-8')
    
    # ذخیره تحلیل مشتریان
    customer_segments = analytics.analyze_customer_segments()
    customer_segments.to_csv(f"{output_dir}/customer_segments_analysis.csv", encoding='utf-8')
    
    # ذخیره تحلیل مسیرها
    route_performance = analytics.analyze_route_performance()
    route_performance.to_csv(f"{output_dir}/route_performance_analysis.csv", encoding='utf-8')
    
    # ذخیره تحلیل هواپیماها
    aircraft_efficiency = analytics.analyze_aircraft_efficiency()
    aircraft_efficiency.to_csv(f"{output_dir}/aircraft_efficiency_analysis.csv", encoding='utf-8')
    
    # ذخیره بینش‌ها
    insights = analytics.generate_insights()
    insights_df = pd.DataFrame(list(insights.items()), columns=['Metric', 'Value'])
    insights_df.to_csv(f"{output_dir}/key_insights.csv", index=False, encoding='utf-8')
    
    print(f"\nنتایج تحلیل در پوشه {output_dir} ذخیره شد")

# ذخیره نتایج
save_analysis_results(analytics)

# =============================================================================
# 11. مثال پیشرفته: پیش‌بینی تقاضا
# =============================================================================

def predict_demand_trends(bookings_df):
    """پیش‌بینی روند تقاضا"""
    # تبدیل تاریخ به datetime
    bookings_df['booking_date'] = pd.to_datetime(bookings_df['booking_date'])
    
    # گروه‌بندی بر اساس تاریخ
    daily_bookings = bookings_df.groupby('booking_date').agg({
        'booking_id': 'count',
        'ticket_price': 'mean'
    }).reset_index()
    
    # محاسبه میانگین متحرک
    daily_bookings['booking_trend'] = daily_bookings['booking_id'].rolling(window=3).mean()
    
    # پیش‌بینی ساده (میانگین 3 روز گذشته)
    last_3_days_avg = daily_bookings['booking_id'].tail(3).mean()
    
    return {
        'daily_bookings': daily_bookings,
        'predicted_demand': last_3_days_avg,
        'trend': 'افزایشی' if daily_bookings['booking_trend'].iloc[-1] > daily_bookings['booking_trend'].iloc[-2] else 'کاهشی'
    }

# پیش‌بینی تقاضا
demand_prediction = predict_demand_trends(df_bookings)
print(f"\nپیش‌بینی تقاضا:")
print(f"تقاضای پیش‌بینی شده: {demand_prediction['predicted_demand']:.1f} رزرو در روز")
print(f"روند: {demand_prediction['trend']}")

print("\n" + "="*60)
print("آموزش تحلیل داده‌ها با Pandas تکمیل شد!")
print("="*60)
