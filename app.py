# app.py - برنامه اصلی با منوی تعاملی
import sys
import os

# افزودن مسیر src به مسیرهای جستجوی پایتون
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from data_loader import load_gas_data, get_gas_list
from gas_selector import GasSelector

def display_header():
    """نمایش هدر برنامه"""
    print("\n" + "="*70)
    print("💨 سیستم انتخاب گاز محافظ در جوشکاری GMAW")
    print("   (Shielding Gas Selector)")
    print("   بر اساس جنس فلز، ضخامت و حالت انتقال فلز")
    print("="*70)

def get_user_input():
    """گرفتن ورودی از کاربر"""
    print("\n📥 لطفاً اطلاعات زیر را وارد کنید:\n")
    
    print("【 جنس فلز 】")
    print("   گزینه‌ها: فولاد_کربنی, فولاد_زنگ‌نزن, آلومینیوم, منیزیم, مس")
    material = input("   جنس فلز: ").strip()
    
    print("\n【 حالت انتقال فلز 】")
    print("   گزینه‌ها: Short Circuit, Globular, Spray, Pulsed")
    transfer_mode = input("   حالت انتقال: ").strip()
    
    print("\n【 ضخامت ورق (اختیاری) 】")
    thickness_input = input("   ضخامت (mm) (یا Enter برای رد کردن): ").strip()
    thickness = float(thickness_input) if thickness_input else None
    
    return {
        'material': material,
        'transfer_mode': transfer_mode,
        'thickness': thickness
    }

def display_result(result, inputs):
    """نمایش نتایج"""
    print("\n" + "="*70)
    print("📊 نتیجه انتخاب گاز محافظ:")
    print("="*70)
    
    print(f"\n🔧 پارامترهای ورودی:")
    print(f"   جنس فلز: {inputs['material']}")
    print(f"   حالت انتقال: {inputs['transfer_mode']}")
    if inputs['thickness']:
        print(f"   ضخامت: {inputs['thickness']} mm")
    
    if result['selected_gas'] is None:
        print(f"\n❌ {result['message']}")
        print("💡 توصیه‌ها:")
        for rec in result['recommendations']:
            print(f"   {rec}")
        return
    
    print(f"\n✅ گاز انتخاب‌شده: {result['selected_gas']}")
    print(f"📝 ترکیب: {result['composition']}")
    print(f"💨 دبی پیشنهادی: {result['flow_rate']} L/min")
    print(f"📌 کاربرد: {result['application']}")
    
    if result['advantages']:
        print(f"\n✅ مزایا: {result['advantages']}")
    if result['disadvantages']:
        print(f"⚠️ معایب: {result['disadvantages']}")
    
    print("\n💡 توصیه‌ها:")
    for rec in result['recommendations']:
        print(f"   {rec}")
    
    if result['warnings']:
        print("\n⚠️ هشدارها:")
        for warn in result['warnings']:
            print(f"   {warn}")
    
    if result['alternatives']:
        print("\n🔸 گزینه‌های جایگزین:")
        for alt in result['alternatives']:
            print(f"   - {alt['نام_گاز']}: {alt['ترکیب']} (دبی: {alt['دبی_پیشنهادی_L_min']} L/min)")
    
    print("\n" + "="*70)

def show_all_gases():
    """نمایش همه گازهای موجود"""
    print("\n📋 لیست همه گازهای محافظ:")
    print("-"*70)
    
    df = load_gas_data()
    print(df.to_string(index=False))

def main():
    """برنامه اصلی"""
    
    display_header()
    
    # بارگذاری دیتابیس
    try:
        df = load_gas_data()
        print(f"✅ دیتابیس با {len(df)} گاز بارگذاری شد!")
    except Exception as e:
        print(f"❌ خطا در بارگذاری دیتابیس: {e}")
        return
    
    # ایجاد شیء انتخاب‌کننده
    selector = GasSelector()
    
    while True:
        print("\n" + "-"*70)
        print("📋 منوی اصلی:")
        print("  1. 🔍 انتخاب گاز محافظ")
        print("  2. 📋 مشاهده همه گازها")
        print("  3. 🚪 خروج")
        print("-"*70)
        
        choice = input("👉 انتخاب شما (1-3): ")
        
        if choice == '1':
            # دریافت ورودی
            inputs = get_user_input()
            
            print("\n🔄 در حال انتخاب بهترین گاز...")
            
            try:
                # انتخاب گاز
                result = selector.select_gas(
                    inputs['material'],
                    inputs['transfer_mode'],
                    inputs['thickness']
                )
                
                # نمایش نتایج
                display_result(result, inputs)
                
            except Exception as e:
                print(f"❌ خطا در انتخاب گاز: {e}")
            
        elif choice == '2':
            show_all_gases()
            
        elif choice == '3':
            print("\n👋 خداحافظ! موفق باشید.")
            print("📌 پروژه شما در گیت‌هاب: shielding-gas-selector")
            break
        else:
            print("❌ انتخاب نامعتبر!")

if __name__ == "__main__":
    main()