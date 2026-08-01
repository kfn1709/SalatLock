import time
from datetime import datetime
from prayer_times import get_prayer_times
from lock_screen import start_15min_lock

def main():
    print("=== تطبيق SalatLock شغال ويراقب مواعيد الصلاة ===")
    timings = get_prayer_times()
    if not timings:
        print("تعذر جلب المواقيت.")
        return

    prayers = ['Fajr', 'Dhuhr', 'Asr', 'Maghrib', 'Isha']
    print("\n[+] يتم الآن الانتظار لحلول وقت الصلاة القادمة...\n")

    while True:
        now = datetime.now().strftime("%H:%M")
        for prayer in prayers:
            if now == timings[prayer]:
                print(f"\n⏰ حان الآن وقت صلاة {prayer}!")
                start_15min_lock()
                time.sleep(60)
        time.sleep(10)

if __name__ == "__main__":
    main()
