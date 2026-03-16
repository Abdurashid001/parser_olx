import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime, timedelta

# 🔹 Foydalanuvchidan input olish
search = input("Qaysi qurilma qidirilsin? 👉 ")
target_date = input("Qaysi sanada qo‘yilgan e’lon kerak? (masalan: 21 avgust yoki kecha/bugun) 👉 ").lower()

# 🔹 Sana normalizatsiya qilish
today = datetime.today()
if target_date == "bugun":
    target_date = today.strftime("%-d %B").lower()
elif target_date == "kecha":
    target_date = (today - timedelta(days=1)).strftime("%-d %B").lower()

ads = []
page = 1

while True:
    url = f"https://www.olx.uz/list/q-{search}/?page={page}"
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, "html.parser")
    items = soup.find_all("div", {"data-cy": "l-card"})

    if not items:
        break

    for item in items:
        title = item.find("h6")
        price = item.find("p", {"data-testid": "ad-price"})
        date = item.find("p", {"data-testid": "location-date"})

        if title and price and date:
            ad_date = date.text.strip().lower()
            if target_date in ad_date:  # 🔑 Sana bo‘yicha filter
                ads.append({
                    "Sarlavha": title.text.strip(),
                    "Narx": price.text.strip(),
                    "Sana": ad_date
                })

    print(f"✅ {page}-sahifa tekshirilmoqda...")
    page += 1

# 🔹 Excelga yozish
if ads:
    df = pd.DataFrame(ads)
    filename = f"olx_{search}_{target_date}.xlsx"
    df.to_excel(filename, index=False)
    print(f"\n📂 Natija: {filename} fayliga saqlandi!")
else:
    print("❌ Shu sanada e’lon topilmadi.")
