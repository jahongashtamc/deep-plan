# DEEPX: chuqur fikrlash rejimi

Qachon majburiy: reja tuzishda, arxitektura tanlashda, har xato/bug tahlilida, "bilmayman nega" holatida, 2 marta urinish muvaffaqiyatsiz bo'lganda.
Qachon shart emas: aniq, kichik, xavfsiz bosqichlar (fayl nomini o'zgartirish va h.k.).

## Faollashtirish
- Platforma kengaytirilgan fikrlash (extended thinking / reasoning) imkonini bersa, uni eng yuqori darajada ishlat. Agar sozlama foydalanuvchi qo'lida bo'lsa, unga ayt: "Chuqur fikrlash rejimini yoqing".
- Rejim sozlamasini skill o'zi yoqa olmaydi. U agentni quyidagi tartibga majburlaydi.

## Tartib (har chuqur masalada)
1. **Muammoni aniqla.** Nima kutilgan, nima bo'ldi, qaysi dalil bor. Taxminni dalildan ajrat.
2. **Kamida 3 ta gipoteza** yoz (eng aniq bo'lmaganini ham). Har biriga: qaysi dalil qo'llab-quvvatlaydi, qaysi dalil rad etadi, uni qanday TEZ tekshiraman.
3. **Rad etuvchi dalil qidir.** Sevimli gipotezangni buzishga urin. Faqat tasdiqlovchi dalil yig'ish xato.
4. **Eng arzon tajribadan boshla.** Log, kichik skript, bitta buyruq. O'qib "ehtimol" deb qolma, ishga tushirib ko'r.
5. **Tanla va asosla.** Nega bu, nega boshqalari emas. Ishonch darajasi: yuqori / o'rta / past.
6. **Tekshir.** Qaror ishlaganini dalil bilan ko'rsat. Ishlamasa, 2-qadamga qayt, gipotezalarni yangila.

## Yuzaki ishlashning belgilari (shularni sezsang, to'xta)
- "Ehtimol shu" deb tekshirmasdan tuzatish.
- Alomatni yopish (try/except, `if x is None: return`, vaqtincha sleep) va sababni tegmaslik.
- Bitta gipoteza bilan ishlash.
- O'qimagan faylni "tushundim" deb hisoblash.
- Xatoni ko'rib, boshqa joyda ham borligini tekshirmaslik.

## Cheklov
Chuqurlik cheksiz emas. 3 ta muvaffaqiyatsiz urinishdan keyin to'xta, taxminlaringni ro'yxatga yoz, multi-miya (`multi-miya.md`) bilan qayta ko'rib chiq yoki foydalanuvchiga aniq savol ber.
