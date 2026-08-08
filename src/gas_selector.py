# src/gas_selector.py
from data_loader import load_gas_data, get_gas_by_material, get_gas_properties

class GasSelector:
    """
    کلاس انتخاب گاز محافظ در GMAW
    بر اساس جنس فلز، ضخامت و حالت انتقال فلز
    """
    
    def __init__(self):
        """بارگذاری دیتابیس در زمان ایجاد شیء"""
        self.df = load_gas_data()
    
    def select_gas(self, material, transfer_mode, thickness=None):
        """
        انتخاب بهترین گاز محافظ بر اساس پارامترها
        
        ورودی:
            material: جنس فلز (مثلاً فولاد_کربنی)
            transfer_mode: حالت انتقال (Short Circuit, Spray, Pulsed)
            thickness: ضخامت ورق (اختیاری)
        
        خروجی:
            دیکشنری شامل گاز انتخاب‌شده و توصیه‌ها
        """
        # پیدا کردن گازهای مناسب برای این ماده و حالت انتقال
        candidates = get_gas_by_material(material, transfer_mode)
        
        if len(candidates) == 0:
            return {
                'selected_gas': None,
                'message': '⚠️ هیچ گاز مناسبی برای این ترکیب یافت نشد!',
                'recommendations': ['از گازهای عمومی مثل Ar+CO₂ استفاده کنید.']
            }
        
        # انتخاب بهترین گاز (اولین گاز در لیست)
        best = candidates[0]
        
        # تولید توصیه‌ها
        recommendations = []
        warnings = []
        
        # توصیه بر اساس ضخامت
        if thickness:
            if thickness < 3:
                recommendations.append(f"✅ ضخامت {thickness}mm کم است. از گاز {best['نام_گاز']} با دبی پایین‌تر استفاده کنید.")
            elif thickness > 10:
                recommendations.append(f"✅ ضخامت {thickness}mm زیاد است. از گاز {best['نام_گاز']} با دبی بالاتر استفاده کنید.")
            else:
                recommendations.append(f"✅ ضخامت {thickness}mm مناسب است. از دبی پیشنهادی استفاده کنید.")
        
        # توصیه بر اساس مزایا و معایب
        if best['مزایا']:
            recommendations.append(f"✅ مزایا: {best['مزایا']}")
        if best['معایب']:
            warnings.append(f"⚠️ معایب: {best['معایب']}")
        
        # پیشنهاد گزینه جایگزین
        if len(candidates) > 1:
            recommendations.append(f"💡 گزینه جایگزین: {candidates[1]['نام_گاز']} - {candidates[1]['ترکیب']}")
        
        return {
            'selected_gas': best['نام_گاز'],
            'composition': best['ترکیب'],
            'flow_rate': best['دبی_پیشنهادی_L_min'],
            'advantages': best['مزایا'],
            'disadvantages': best['معایب'],
            'application': best['کاربرد'],
            'recommendations': recommendations,
            'warnings': warnings,
            'alternatives': candidates[1:3] if len(candidates) > 1 else []
        }
    
    def get_all_gases_for_material(self, material):
        """
        دریافت همه گازهای مناسب برای یک ماده خاص
        """
        return get_gas_by_material(material)

# تست سریع
if __name__ == "__main__":
    print("🧪 تست کلاس انتخاب گاز محافظ...")
    
    selector = GasSelector()
    
    # تست ۱: فولاد کربنی با حالت Spray
    print("\n📊 تست ۱ - فولاد_کربنی، حالت Spray، ضخامت 8mm:")
    result = selector.select_gas('فولاد_کربنی', 'Spray', thickness=8)
    if result['selected_gas']:
        print(f"   ✅ گاز انتخاب‌شده: {result['selected_gas']}")
        print(f"   📝 ترکیب: {result['composition']}")
        print(f"   💨 دبی: {result['flow_rate']} L/min")
        print("   💡 توصیه‌ها:")
        for rec in result['recommendations']:
            print(f"      {rec}")
        if result['warnings']:
            print("   ⚠️ هشدارها:")
            for warn in result['warnings']:
                print(f"      {warn}")
    
    # تست ۲: آلومینیوم با حالت Pulsed
    print("\n📊 تست ۲ - آلومینیوم، حالت Pulsed:")
    result = selector.select_gas('آلومینیوم', 'Pulsed')
    if result['selected_gas']:
        print(f"   ✅ گاز انتخاب‌شده: {result['selected_gas']}")
        print(f"   📝 ترکیب: {result['composition']}")
        print(f"   💨 دبی: {result['flow_rate']} L/min")
        print("   💡 توصیه‌ها:")
        for rec in result['recommendations']:
            print(f"      {rec}")