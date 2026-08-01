import time
import os
import random

AZKAR = [
    "أستغفر الله العظيم وأتوب إليه",
    "سبحان الله وبحمده، سبحان الله العظيم",
    "لا إله إلا الله وحده لا شريك له، له الملك وله الحمد وهو على كل شيء قدير",
    "اللهم أعني على ذكرك وشكرك وحسن عبادتك",
    "قال رسول الله ﷺ: (أحب الكلام إلى الله أربع: سبحان الله، والحمد لله، ولا إله إلا الله، والله أكبر)"
]

def start_15min_lock():
    total_seconds = 15 * 60
    
    while total_seconds > 0:
        mins, secs = divmod(total_seconds, 60)
        timer = f"{mins:02d}:{secs:02d}"
        current_zekr = random.choice(AZKAR)
        
        os.system('clear')
        print("="*45)
        print(f"       ⏱️  الوقت المتبقي لفتح الهاتف: {timer}")
        print("="*45)
        print("\n💬 ذكر الدقيقة:\n")
        print(f"   » {current_zekr} «\n")
        print("="*45)
        print("تقبل الله صلاتك ومصالحك 🤲")
        
        time.sleep(1)
        total_seconds -= 1

    print("\n✅ انتهت الـ 15 دقيقة! تم فتح الهاتف.")

if __name__ == "__main__":
    start_15min_lock()
