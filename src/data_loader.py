# src/data_loader.py
import pandas as pd
import os

def load_gas_data():
    """
    بارگذاری دیتابیس گازهای محافظ
    خروجی: DataFrame شامل مشخصات گازها
    """
    file_path = os.path.join('data', 'shielding_gas_data.csv')
    df = pd.read_csv(file_path)
    return df

def get_gas_list():
    """
    دریافت لیست اسامی گازها
    خروجی: لیستی از نام‌های گازها
    """
    df = load_gas_data()
    return df['نام_گاز'].tolist()

def get_gas_by_material(material, transfer_mode=None):
    """
    دریافت گازهای مناسب برای یک ماده خاص
    ورودی: نام ماده، (اختیاری) حالت انتقال
    خروجی: لیستی از گازهای مناسب
    """
    df = load_gas_data()
    
    # فیلتر بر اساس ماده
    matched = df[df['مناسب_برای'].str.contains(material, na=False)]
    
    # اگر حالت انتقال مشخص شده، فیلتر کن
    if transfer_mode:
        matched = matched[matched['حالت_انتقال_مناسب'].str.contains(transfer_mode, na=False)]
    
    return matched.to_dict('records')

def get_gas_properties(gas_name):
    """
    دریافت مشخصات یک گاز خاص
    ورودی: نام گاز
    خروجی: دیکشنری شامل مشخصات گاز
    """
    df = load_gas_data()
    row = df[df['نام_گاز'] == gas_name]
    if len(row) == 0:
        return None
    return row.iloc[0].to_dict()

# تست سریع
if __name__ == "__main__":
    print("🧪 تست بارگذاری دیتابیس گازهای محافظ...")
    
    df = load_gas_data()
    print(f"✅ دیتابیس با {len(df)} گاز بارگذاری شد!")
    print("\n📋 لیست گازها:")
    for gas in get_gas_list():
        print(f"   - {gas}")
    
    print("\n📊 گازهای مناسب برای فولاد_کربنی:")
    gases = get_gas_by_material('فولاد_کربنی')
    for gas in gases:
        print(f"   - {gas['نام_گاز']}: {gas['ترکیب']} (دبی: {gas['دبی_پیشنهادی_L_min']} L/min)")