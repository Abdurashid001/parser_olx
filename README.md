# OLX.uz Parser

Bu skript OLX.uz saytidan e'lonlarni qidirish va ularni Excel faylga saqlash uchun mo'ljallangan. Dastur foydalanuvchidan qidirilayotgan narsaning nomini va qaysi sanada qo'yilgan e'lonlar kerakligini so'raydi. Natijalar ko'rib chiqilgandan keyin mos tushgan barcha e'lonlar (sarlavhasi, narxi va joylashgan sanasi bilan) `.xlsx` formatidagi faylga saqlanadi.

## Imkoniyatlar
- Istalgan mahsulot yoki xizmatni qidirish
- "Bugun", "Kecha" yoki aniq sana bo'yicha e'lonlarni filtrlash
- Topilgan natijalarni to'g'ridan-to'g'ri Excel fayliga saqlash

## Talablar
Ushbu skriptni ishga tushirish uchun quyidagi kutubxonalar o'rnatilgan bo'lishi kerak:
- `requests`
- `beautifulsoup4`
- `pandas`
- `openpyxl` (Excel fayllarni yaratish uchun pandasga kerak bo'ladi)

Kutubxonalarni o'rnatish uchun:
```bash
pip install requests beautifulsoup4 pandas openpyxl
```

## Qanday foydalaniladi?
1. Skriptni ishga tushiring:
```bash
python olx_parser.py
```
2. So'rovnomani to'ldiring:
   - **"Qaysi qurilma qidirilsin? 👉"** - qidirmoqchi bo'lgan narsangizni kiriting (masalan: `iphone 15`).
   - **"Qaysi sanada qo‘yilgan e’lon kerak? 👉"** - "bugun", "kecha" yoki "21 avgust" kabi sanani kiriting.
3. Skript barcha sahifalarni ko'rib chiqadi va mos keluvchi natijalarni `.xlsx` fayliga saqlab beradi.
