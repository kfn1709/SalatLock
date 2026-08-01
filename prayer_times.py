import requests

CITY = "Casablanca"
COUNTRY = "Morocco"

def get_prayer_times():
    url = f"http://api.aladhan.com/v1/timingsByCity?city={CITY}&country={COUNTRY}&method=3"
    try:
        response = requests.get(url)
        data = response.json()
        return data['data']['timings']
    except Exception as e:
        print("خطأ في جلب المواقيت:", e)
        return None

if __name__ == "__main__":
    t = get_prayer_times()
    if t:
        print("مواقيت الصلاة اليوم:", t)
