# Ildiz sabab protokoli (yuzaki qarama)

Qoida: **alomatni emas, sababni tuzat.** Xato ko'ringan joy ko'pincha xato yaratilgan joy emas.
Xato tahlili DEEPX bilan (`deepx.md`) olib boriladi. Har xato `.deep-plan/DEBUG.md` ga yoziladi.

## Qadamlar
1. **Takrorla.** Xatoni ishonchli takrorlaydigan eng qisqa qadamlarni top (minimal namuna). Takrorlay olmasang, tuzatma: avval ko'proq ma'lumot yig' (log, versiya, muhit, kirish ma'lumoti) yoki foydalanuvchidan so'ra.
2. **Dalil yig'.** To'liq xato matni va stack trace, log, `git log/diff` (nima o'zgargan), kirish va chiqish ma'lumoti, muhit versiyalari. Qanday ishlashini taxmin qilma, o'qi.
3. **Gipotezalar.** Kamida 3 ta; (ixtiyoriy) multi-miya bilan mustaqil. Har birini eng yuqori va eng arzon tajriba bilan tekshir (print/log, kichik skript, `git bisect`).
4. **5 nega.** "Nega bu bo'ldi?" ni sabab dizayn yoki taxmin darajasiga yetguncha ber. To'xtash belgisi: sabab o'zgartirilsa, xato qaytib kelmaydi.
5. **Dalil bilan tasdiqla.** Ildiz sabab: "agar shu bo'lsa, X ni ko'raman" deb bashorat qil va ko'rsat. Bashorat chiqmasa, sabab noto'g'ri.
6. **Sababni tuzat.** Eng kichik to'g'ri o'zgarish. Quyidagilar tuzatish EMAS: xatoni yutish (`except: pass`), tekshiruvni o'chirish, vaqtincha `sleep`, testni o'chirish.
7. **Shu naqshni boshqa joydan qidir.** Xuddi shu xato qayerda yana bor? (`grep` yoki skaner). Hammasini tuzat yoki DEBUG.md ga ro'yxat qil.
8. **Regressiya testi.** Xatoni ushlaydigan test yoz: tuzatishdan oldin yiqilsin, keyin o'tsin. Test yozib bo'lmasa, sababini yoz.
9. **Tekshir.** Asl takrorlash qadamlari, butun test to'plami. Natijani TEST.md ga yoz.
10. **Yoz.** DEBUG.md: `Alomat / Ildiz sabab / Dalil / Tuzatish / Tekshiruv`.

## To'xtash qoidasi
Ketma-ket 3 ta tuzatish ishlamasa: to'xta. Taxminlaringni ro'yxatga ol, qaysi biri dalilsiz ekanini belgila, multi-miya bilan qayta ko'r yoki foydalanuvchiga ayt. Tasodifan o'zgartirib ko'rishni davom ettirma.

## Aytilmaydigan gaplar
"Endi ishlashi kerak" ishlatma: ishga tushir va chiqishni ko'rsat. Ishga tushira olmasang, "tekshirilmadi" deb yoz.
