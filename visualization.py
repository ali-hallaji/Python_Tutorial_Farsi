# -*- coding: utf-8 -*-
"""
آموزش مصورسازی داده‌ها در پایتون
مثال‌های کاربردی برای داشبوردهای هواپیمایی
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# تنظیم فونت فارسی
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

# =============================================================================
# 1. اصول اولیه Matplotlib
# =============================================================================

def create_sample_data():
    """ایجاد داده‌های نمونه برای مصورسازی"""
    
    # داده‌های پروازها
    flights_data = {
        'month': ['فروردین', 'اردیبهشت', 'خرداد', 'تیر', 'مرداد', 'شهریور'],
        'domestic_flights': [120, 135, 150, 180, 165, 140],
        'international_flights': [45, 50, 55, 60, 55, 50],
        'passengers': [25000, 28000, 32000, 38000, 35000, 30000],
        'revenue': [1250000000, 1400000000, 1600000000, 1900000000, 1750000000, 1500000000]
    }
    
    # داده‌های مسیرها
    routes_data = {
        'route': ['تهران-مشهد', 'تهران-اصفهان', 'تهران-شیراز', 'تهران-دبی', 'تهران-استانبول'],
        'passengers': [45000, 32000, 28000, 15000, 12000],
        'revenue': [2250000000, 1600000000, 1400000000, 1200000000, 1000000000]
    }
    
    # داده‌های هواپیماها
    aircraft_data = {
        'aircraft_type': ['Boeing 737', 'Airbus A320', 'Boeing 777', 'Airbus A330'],
        'count': [8, 6, 3, 2],
        'capacity': [180, 150, 300, 250],
        'utilization': [85, 90, 75, 80]
    }
    
    return pd.DataFrame(flights_data), pd.DataFrame(routes_data), pd.DataFrame(aircraft_data)

# ایجاد داده‌های نمونه
df_monthly, df_routes, df_aircraft = create_sample_data()

# =============================================================================
# 2. نمودارهای خطی
# =============================================================================

def create_line_charts():
    """ایجاد نمودارهای خطی"""
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('آمار ماهانه پروازها و مسافران', fontsize=16, fontweight='bold')
    
    # نمودار تعداد پروازها
    axes[0, 0].plot(df_monthly['month'], df_monthly['domestic_flights'], 
                    marker='o', linewidth=2, label='پروازهای داخلی')
    axes[0, 0].plot(df_monthly['month'], df_monthly['international_flights'], 
                    marker='s', linewidth=2, label='پروازهای بین‌المللی')
    axes[0, 0].set_title('تعداد پروازها بر اساس ماه')
    axes[0, 0].set_ylabel('تعداد پروازها')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # نمودار تعداد مسافران
    axes[0, 1].plot(df_monthly['month'], df_monthly['passengers'], 
                    marker='o', linewidth=2, color='green')
    axes[0, 1].set_title('تعداد مسافران بر اساس ماه')
    axes[0, 1].set_ylabel('تعداد مسافران')
    axes[0, 1].grid(True, alpha=0.3)
    
    # نمودار درآمد
    axes[1, 0].plot(df_monthly['month'], df_monthly['revenue'], 
                    marker='o', linewidth=2, color='red')
    axes[1, 0].set_title('درآمد بر اساس ماه')
    axes[1, 0].set_ylabel('درآمد (تومان)')
    axes[1, 0].grid(True, alpha=0.3)
    
    # نمودار ترکیبی
    ax2 = axes[1, 1].twinx()
    line1 = axes[1, 1].plot(df_monthly['month'], df_monthly['passengers'], 
                           marker='o', linewidth=2, color='blue', label='مسافران')
    line2 = ax2.plot(df_monthly['month'], df_monthly['revenue'], 
                    marker='s', linewidth=2, color='orange', label='درآمد')
    
    axes[1, 1].set_title('مسافران و درآمد')
    axes[1, 1].set_ylabel('تعداد مسافران', color='blue')
    ax2.set_ylabel('درآمد (تومان)', color='orange')
    
    # ترکیب legend ها
    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    axes[1, 1].legend(lines, labels, loc='upper left')
    
    plt.tight_layout()
    plt.savefig('airline_monthly_stats.png', dpi=300, bbox_inches='tight')
    plt.show()

# =============================================================================
# 3. نمودارهای ستونی
# =============================================================================

def create_bar_charts():
    """ایجاد نمودارهای ستونی"""
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('تحلیل مسیرها و هواپیماها', fontsize=16, fontweight='bold')
    
    # نمودار مسافران بر اساس مسیر
    axes[0, 0].bar(df_routes['route'], df_routes['passengers'], 
                   color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd'])
    axes[0, 0].set_title('تعداد مسافران بر اساس مسیر')
    axes[0, 0].set_ylabel('تعداد مسافران')
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # نمودار درآمد بر اساس مسیر
    axes[0, 1].bar(df_routes['route'], df_routes['revenue'], 
                   color=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#ff99cc'])
    axes[0, 1].set_title('درآمد بر اساس مسیر')
    axes[0, 1].set_ylabel('درآمد (تومان)')
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # نمودار تعداد هواپیماها
    axes[1, 0].bar(df_aircraft['aircraft_type'], df_aircraft['count'], 
                   color=['#8dd3c7', '#ffffb3', '#bebada', '#fb8072'])
    axes[1, 0].set_title('تعداد هواپیماها بر اساس نوع')
    axes[1, 0].set_ylabel('تعداد هواپیماها')
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    # نمودار نرخ استفاده
    bars = axes[1, 1].bar(df_aircraft['aircraft_type'], df_aircraft['utilization'], 
                          color=['#a6cee3', '#1f78b4', '#b2df8a', '#33a02c'])
    axes[1, 1].set_title('نرخ استفاده هواپیماها')
    axes[1, 1].set_ylabel('نرخ استفاده (%)')
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    # اضافه کردن مقادیر روی ستون‌ها
    for bar in bars:
        height = bar.get_height()
        axes[1, 1].text(bar.get_x() + bar.get_width()/2., height + 1,
                        f'{height}%', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('airline_bar_charts.png', dpi=300, bbox_inches='tight')
    plt.show()

# =============================================================================
# 4. نمودارهای دایره‌ای
# =============================================================================

def create_pie_charts():
    """ایجاد نمودارهای دایره‌ای"""
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    fig.suptitle('توزیع داده‌های هواپیمایی', fontsize=16, fontweight='bold')
    
    # توزیع پروازها
    domestic_pct = df_monthly['domestic_flights'].sum()
    international_pct = df_monthly['international_flights'].sum()
    
    axes[0].pie([domestic_pct, international_pct], 
                labels=['داخلی', 'بین‌المللی'],
                autopct='%1.1f%%',
                colors=['#ff9999', '#66b3ff'],
                startangle=90)
    axes[0].set_title('توزیع پروازها')
    
    # توزیع مسافران بر اساس مسیر
    axes[1].pie(df_routes['passengers'], 
                labels=df_routes['route'],
                autopct='%1.1f%%',
                colors=['#8dd3c7', '#ffffb3', '#bebada', '#fb8072', '#80b1d3'],
                startangle=45)
    axes[1].set_title('توزیع مسافران بر اساس مسیر')
    
    # توزیع هواپیماها
    axes[2].pie(df_aircraft['count'], 
                labels=df_aircraft['aircraft_type'],
                autopct='%1.1f%%',
                colors=['#a6cee3', '#1f78b4', '#b2df8a', '#33a02c'],
                startangle=90)
    axes[2].set_title('توزیع ناوگان هواپیماها')
    
    plt.tight_layout()
    plt.savefig('airline_pie_charts.png', dpi=300, bbox_inches='tight')
    plt.show()

# =============================================================================
# 5. نمودارهای پراکندگی
# =============================================================================

def create_scatter_plots():
    """ایجاد نمودارهای پراکندگی"""
    
    # ایجاد داده‌های نمونه برای همبستگی
    np.random.seed(42)
    n_flights = 100
    
    flight_data = {
        'passengers': np.random.normal(150, 30, n_flights),
        'revenue': np.random.normal(750000, 150000, n_flights),
        'delay_minutes': np.random.exponential(10, n_flights),
        'distance': np.random.normal(800, 200, n_flights),
        'fuel_cost': np.random.normal(50000, 10000, n_flights)
    }
    
    df_flights = pd.DataFrame(flight_data)
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('تحلیل همبستگی متغیرهای پرواز', fontsize=16, fontweight='bold')
    
    # مسافران در مقابل درآمد
    axes[0, 0].scatter(df_flights['passengers'], df_flights['revenue'], 
                       alpha=0.6, color='blue')
    axes[0, 0].set_xlabel('تعداد مسافران')
    axes[0, 0].set_ylabel('درآمد (تومان)')
    axes[0, 0].set_title('مسافران در مقابل درآمد')
    axes[0, 0].grid(True, alpha=0.3)
    
    # تأخیر در مقابل مسافران
    axes[0, 1].scatter(df_flights['delay_minutes'], df_flights['passengers'], 
                       alpha=0.6, color='red')
    axes[0, 1].set_xlabel('تأخیر (دقیقه)')
    axes[0, 1].set_ylabel('تعداد مسافران')
    axes[0, 1].set_title('تأخیر در مقابل مسافران')
    axes[0, 1].grid(True, alpha=0.3)
    
    # فاصله در مقابل هزینه سوخت
    axes[1, 0].scatter(df_flights['distance'], df_flights['fuel_cost'], 
                       alpha=0.6, color='green')
    axes[1, 0].set_xlabel('فاصله (کیلومتر)')
    axes[1, 0].set_ylabel('هزینه سوخت (تومان)')
    axes[1, 0].set_title('فاصله در مقابل هزینه سوخت')
    axes[1, 0].grid(True, alpha=0.3)
    
    # درآمد در مقابل هزینه سوخت
    axes[1, 1].scatter(df_flights['revenue'], df_flights['fuel_cost'], 
                       alpha=0.6, color='purple')
    axes[1, 1].set_xlabel('درآمد (تومان)')
    axes[1, 1].set_ylabel('هزینه سوخت (تومان)')
    axes[1, 1].set_title('درآمد در مقابل هزینه سوخت')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('airline_scatter_plots.png', dpi=300, bbox_inches='tight')
    plt.show()

# =============================================================================
# 6. نمودارهای هیستوگرام
# =============================================================================

def create_histograms():
    """ایجاد نمودارهای هیستوگرام"""
    
    # ایجاد داده‌های نمونه
    np.random.seed(42)
    
    passenger_ages = np.random.normal(35, 12, 1000)
    flight_delays = np.random.exponential(15, 1000)
    ticket_prices = np.random.normal(600000, 150000, 1000)
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('توزیع متغیرهای هواپیمایی', fontsize=16, fontweight='bold')
    
    # توزیع سن مسافران
    axes[0, 0].hist(passenger_ages, bins=30, alpha=0.7, color='skyblue', edgecolor='black')
    axes[0, 0].set_xlabel('سن مسافران')
    axes[0, 0].set_ylabel('فراوانی')
    axes[0, 0].set_title('توزیع سن مسافران')
    axes[0, 0].grid(True, alpha=0.3)
    
    # توزیع تأخیر پروازها
    axes[0, 1].hist(flight_delays, bins=30, alpha=0.7, color='lightcoral', edgecolor='black')
    axes[0, 1].set_xlabel('تأخیر (دقیقه)')
    axes[0, 1].set_ylabel('فراوانی')
    axes[0, 1].set_title('توزیع تأخیر پروازها')
    axes[0, 1].grid(True, alpha=0.3)
    
    # توزیع قیمت بلیط‌ها
    axes[1, 0].hist(ticket_prices, bins=30, alpha=0.7, color='lightgreen', edgecolor='black')
    axes[1, 0].set_xlabel('قیمت بلیط (تومان)')
    axes[1, 0].set_ylabel('فراوانی')
    axes[1, 0].set_title('توزیع قیمت بلیط‌ها')
    axes[1, 0].grid(True, alpha=0.3)
    
    # توزیع ترکیبی
    axes[1, 1].hist([passenger_ages, flight_delays], bins=20, alpha=0.7, 
                    label=['سن مسافران', 'تأخیر پروازها'], 
                    color=['skyblue', 'lightcoral'])
    axes[1, 1].set_xlabel('مقدار')
    axes[1, 1].set_ylabel('فراوانی')
    axes[1, 1].set_title('توزیع ترکیبی')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('airline_histograms.png', dpi=300, bbox_inches='tight')
    plt.show()

# =============================================================================
# 7. نمودارهای Heatmap
# =============================================================================

def create_heatmaps():
    """ایجاد نمودارهای Heatmap"""
    
    # ایجاد ماتریس همبستگی
    np.random.seed(42)
    data = np.random.randn(100, 5)
    df_corr = pd.DataFrame(data, columns=['مسافران', 'درآمد', 'تأخیر', 'فاصله', 'هزینه'])
    
    # محاسبه همبستگی
    correlation_matrix = df_corr.corr()
    
    # ایجاد داده‌های ماهانه
    months = ['فروردین', 'اردیبهشت', 'خرداد', 'تیر', 'مرداد', 'شهریور']
    routes = ['تهران-مشهد', 'تهران-اصفهان', 'تهران-شیراز', 'تهران-دبی', 'تهران-استانبول']
    
    # ایجاد ماتریس داده‌های ماهانه
    monthly_data = np.random.randint(50, 200, (len(routes), len(months)))
    
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    fig.suptitle('نمودارهای Heatmap', fontsize=16, fontweight='bold')
    
    # Heatmap همبستگی
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, ax=axes[0])
    axes[0].set_title('ماتریس همبستگی متغیرها')
    
    # Heatmap داده‌های ماهانه
    sns.heatmap(monthly_data, annot=True, cmap='YlOrRd',
                xticklabels=months, yticklabels=routes, ax=axes[1])
    axes[1].set_title('آمار ماهانه مسیرها')
    axes[1].set_xlabel('ماه')
    axes[1].set_ylabel('مسیر')
    
    plt.tight_layout()
    plt.savefig('airline_heatmaps.png', dpi=300, bbox_inches='tight')
    plt.show()

# =============================================================================
# 8. داشبورد کامل
# =============================================================================

def create_comprehensive_dashboard():
    """ایجاد داشبورد کامل هواپیمایی"""
    
    fig = plt.figure(figsize=(20, 12))
    gs = fig.add_gridspec(3, 4, hspace=0.3, wspace=0.3)
    
    # عنوان اصلی
    fig.suptitle('داشبورد مدیریت هواپیمایی', fontsize=20, fontweight='bold', y=0.95)
    
    # 1. نمودار خطی پروازها
    ax1 = fig.add_subplot(gs[0, :2])
    ax1.plot(df_monthly['month'], df_monthly['domestic_flights'], 
             marker='o', linewidth=2, label='داخلی')
    ax1.plot(df_monthly['month'], df_monthly['international_flights'], 
             marker='s', linewidth=2, label='بین‌المللی')
    ax1.set_title('روند پروازها', fontsize=14, fontweight='bold')
    ax1.set_ylabel('تعداد پروازها')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # 2. نمودار دایره‌ای توزیع مسافران
    ax2 = fig.add_subplot(gs[0, 2:])
    ax2.pie(df_routes['passengers'], labels=df_routes['route'], autopct='%1.1f%%',
            colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#ff99cc'])
    ax2.set_title('توزیع مسافران بر اساس مسیر', fontsize=14, fontweight='bold')
    
    # 3. نمودار ستونی درآمد
    ax3 = fig.add_subplot(gs[1, :2])
    bars = ax3.bar(df_routes['route'], df_routes['revenue'], 
                   color=['#8dd3c7', '#ffffb3', '#bebada', '#fb8072', '#80b1d3'])
    ax3.set_title('درآمد بر اساس مسیر', fontsize=14, fontweight='bold')
    ax3.set_ylabel('درآمد (تومان)')
    ax3.tick_params(axis='x', rotation=45)
    
    # اضافه کردن مقادیر روی ستون‌ها
    for bar in bars:
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'{height:,.0f}', ha='center', va='bottom', fontsize=8)
    
    # 4. نمودار نرخ استفاده هواپیماها
    ax4 = fig.add_subplot(gs[1, 2:])
    bars = ax4.bar(df_aircraft['aircraft_type'], df_aircraft['utilization'],
                   color=['#a6cee3', '#1f78b4', '#b2df8a', '#33a02c'])
    ax4.set_title('نرخ استفاده هواپیماها', fontsize=14, fontweight='bold')
    ax4.set_ylabel('نرخ استفاده (%)')
    ax4.tick_params(axis='x', rotation=45)
    
    # اضافه کردن مقادیر
    for bar in bars:
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{height}%', ha='center', va='bottom', fontsize=10)
    
    # 5. نمودار هیستوگرام سن مسافران
    ax5 = fig.add_subplot(gs[2, :2])
    np.random.seed(42)
    ages = np.random.normal(35, 12, 1000)
    ax5.hist(ages, bins=30, alpha=0.7, color='skyblue', edgecolor='black')
    ax5.set_title('توزیع سن مسافران', fontsize=14, fontweight='bold')
    ax5.set_xlabel('سن')
    ax5.set_ylabel('فراوانی')
    ax5.grid(True, alpha=0.3)
    
    # 6. نمودار پراکندگی درآمد در مقابل مسافران
    ax6 = fig.add_subplot(gs[2, 2:])
    np.random.seed(42)
    passengers = np.random.normal(150, 30, 100)
    revenue = np.random.normal(750000, 150000, 100)
    ax6.scatter(passengers, revenue, alpha=0.6, color='purple')
    ax6.set_title('درآمد در مقابل مسافران', fontsize=14, fontweight='bold')
    ax6.set_xlabel('تعداد مسافران')
    ax6.set_ylabel('درآمد (تومان)')
    ax6.grid(True, alpha=0.3)
    
    plt.savefig('airline_comprehensive_dashboard.png', dpi=300, bbox_inches='tight')
    plt.show()

# =============================================================================
# 9. تابع اصلی برای اجرای تمام نمودارها
# =============================================================================

def run_all_visualizations():
    """اجرای تمام نمودارها"""
    
    print("شروع ایجاد نمودارهای هواپیمایی...")
    
    print("1. ایجاد نمودارهای خطی...")
    create_line_charts()
    
    print("2. ایجاد نمودارهای ستونی...")
    create_bar_charts()
    
    print("3. ایجاد نمودارهای دایره‌ای...")
    create_pie_charts()
    
    print("4. ایجاد نمودارهای پراکندگی...")
    create_scatter_plots()
    
    print("5. ایجاد نمودارهای هیستوگرام...")
    create_histograms()
    
    print("6. ایجاد نمودارهای Heatmap...")
    create_heatmaps()
    
    print("7. ایجاد داشبورد کامل...")
    create_comprehensive_dashboard()
    
    print("تمام نمودارها با موفقیت ایجاد شدند!")

# اجرای تمام نمودارها
if __name__ == "__main__":
    run_all_visualizations()

print("\n" + "="*60)
print("آموزش مصورسازی داده‌ها تکمیل شد!")
print("="*60)
