# To'liq skaner va barcha tomonlama test

## A. Skaner (mavjud loyiha uchun, 0-bosqichda)
1. `gate.py scan` ni ishga tushir. U tillar, manifestlar, kirish nuqtalari, testlar, TODO belgilari, maxfiy qiymat gumonlari va xavfli naqshlarni avtomatik topadi.
2. Skaner faqat kirish xolos. Keyin o'zing o'qi:
   - README va manifestlar (bog'liqliklar, skriptlar, versiyalar)
   - kirish nuqtasidan boshlab asosiy oqim (ma'lumot qayerdan keladi, qayerga ketadi)
   - xatolarni boshqarish, sozlamalar, tashqi servislarga murojaatlar
   - skaner ko'rsatgan har bir gumon joyni ochib, haqiqiy yoki yolg'on signal ekanini yoz
3. Ishga tushir: o'rnatish, build, mavjud testlar. Natijani ayt (yiqilgan testlar bor bo'lsa, bu SKANER.md da yoziladi, sen yaratmagan xatoni ham yashirma).
4. Tushunmagan joyingni "Bilmaydigan joylar" ga yoz. O'qimagan faylni "tushundim" dema.

## B. Test qatlamlari (TEST.md tuzilmasi)
1. **Ishga tushish:** o'rnatish va build xatosiz, ilova/skript/bot ishga tushadi.
2. **Funksional:** REJA.md dagi har "Tugash sharti" uchun alohida tekshiruv.
3. **Chegara va xato:** bo'sh kiritish, noto'g'ri tur, juda uzun/katta, maxsus belgilar, takroriy so'rov, tarmoq uzilishi, ruxsatsiz urinish, vaqt chegarasi.
4. **Xavfsizlik:** kalit kodda yo'qligi, kiritishni tozalash, ruxsatni tekshirish, bog'liqliklarning ma'lum zaifliklari (`npm audit`, `pip-audit` kabi, mavjud bo'lsa).
5. **Regressiya:** loyihada avval ishlagan funksiyalar va mavjud testlar buzilmagan.
6. **Qo'lda ko'rish:** UI bo'lsa, ishga tushirib ko'r (ekran tasviri, telefon o'lchami, animatsiya). Brauzer/ekran vositasi yo'q bo'lsa, buni "tekshirilmadi" deb yoz.
7. **Tekshirilmaganlar:** halol ro'yxat.

## C. Tsikl
Test → yiqilgan joy → `ildiz-sabab.md` → tuzatish → regressiya testi → butun to'plamni qayta ishga tushirish. Hamma o'tmaguncha yoki qolgani sababi bilan yozilmaguncha "tayyor" dema.

## D. Til bo'yicha tez buyruqlar (mavjud bo'lsa ishlat)
- Python: `pytest -q`, `python -m compileall .`, `pip-audit`, `ruff check .`
- Node: `npm test`, `npm run build`, `npm audit`, `npx tsc --noEmit`
- Go: `go vet ./... && go test ./...`  ·  Rust: `cargo test && cargo clippy`
- Umumiy: `git diff` (nima o'zgardi), `grep -rn "TODO\|FIXME"`.
Test yo'q bo'lsa, eng muhim oqimlar uchun kamida bir nechta test yoz va buni REJA.md ga qadam qilib qo'sh.

## E. Yakuniy darvoza
`gate.py verify` OK bermaguncha "tayyor" deb aytma. U TEST.md va DEBUG.md to'liqligini tekshiradi (mazmunning haqqoniyligi uchun javobgarlik sening zimmangda).
