# Yo'nalish: backend / API / ma'lumotlar bazasi

## Qo'shimcha savollar
- Kim foydalanadi (sayt, mobil ilova, bot, boshqa servis) va taxminan qancha so'rov?
- Qaysi baza (PostgreSQL, SQLite, Redis) va ma'lumotlar qanday bog'langan?
- To'lov yoki tashqi servis (Payme, Click, Telegram, SMS) kerakmi? Qayerda ishlaydi (VPS, bulut)?

## Nimani qidirish
Tanlangan freymvork (FastAPI, Django, Express va h.k.) hozirgi versiyasi, tashqi servis API hujjatlari, shu turdagi API dizayn namunalari.

## "Jonli" mezon
- Har endpoint aniq javob va tushunarli xato kodi qaytaradi, hujjati bor (masalan OpenAPI).
- Migratsiyalar bor, qayta ishga tushganda ma'lumot yo'qolmaydi.
- Haqiqiy so'rov bilan sinab ko'rilgan, jurnal (log) o'qiladigan.

## Xavfsizlik
Autentifikatsiya va ruxsatni har so'rovda tekshirish, SQL parametrlari, kiritishni tekshirish, so'rov chastotasini cheklash, kalitlar `.env` da, to'lov tasdig'i faqat serverda, parollar xeshlangan, CORS aniq sozlangan.
