# deep-plan o'rnatish

1. Skill papkasini agentning skills papkasiga qo'ying (Claude Code: `~/.claude/skills/deep-plan/` yoki loyihada `.claude/skills/deep-plan/`).

2. Majburlash (Claude Code, ixtiyoriy lekin tavsiya etiladi): `.claude/settings.json` ga qo'shing. Yo'lni o'z papkangizga moslang
   (Windows'da `python3` o'rniga `python` yoki `py`).

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit|MultiEdit|NotebookEdit",
        "hooks": [
          { "type": "command", "command": "python3 ~/.claude/skills/deep-plan/scripts/gate.py hook" }
        ]
      }
    ]
  }
}
```

Hook faqat loyihada `.deep-plan/` papkasi bo'lganda ishlaydi (`gate.py init` dan keyin).
Darvoza yopiq bo'lsa, agent kod fayllarini yozolmaydi, faqat `.deep-plan/` ichidagi fayllarni yozadi.

3. Tasdiq haqiqiy bo'lishi uchun: `gate.py approve` buyrug'ini ruxsat ro'yxatiga (allowlist) QO'SHMANG.
   Shunda Claude Code har safar sizdan so'raydi va reja siz "ha" demaguncha tasdiqlanmaydi.
   Hook agentning `TASDIQ: HA` ni qo'lda yozishini va `.tasdiq` muhrini o'zgartirishini bloklaydi.
   Reja tasdiqdan keyin o'zgarsa, muhr mos kelmay qoladi va darvoza yana yopiladi.

4. Cheklov (halol aytganda): hook faqat fayl yozish vositalarini ushlaydi. Agent terminal (Bash) orqali fayl yozsa,
   hook buni to'xtatmaydi. Terminal buyruqlarini ham nazorat qilmoqchi bo'lsangiz, Claude Code'da Bash ruxsatlarini
   "so'rab turish" rejimida qoldiring.

5. Hook yo'q agentlarda (Cursor va h.k.) skill agentga `gate.py check` ni ishga tushirishni buyuradi. Bu kuchsizroq,
   chiqishini o'zingiz ham ko'rib turing.

## Buyruqlar (loyiha papkasida)
`init` · `scan` · `check` · `approve` · `status` · `verify` · `hook`

- `scan`: loyihani skaner qiladi (maxfiy qiymatlar ko'rsatilmaydi, faqat fayl:qator).
- `verify`: "tayyor" deyishdan oldingi darvoza. TEST.md va DEBUG.md to'liq bo'lmaguncha FAIL beradi.
- `hook` faqat kod yozishni to'sadi. `verify` esa agent hisobot berishdan oldin qo'lda ishga tushiriladi (SKILL.md buyuradi).

Qo'lda tekshirish: `python3 scripts/gate.py check`.

## Yo'nalishlar (`yonalishlar/`)
sayt, bot, mobil, backend, oyin, video-3d, ai-agent, trading, xavfsizlik va `umumiy.md` (boshqa sohalar uchun).

## Protokollar (`protokollar/`)
`deepx.md` (chuqur fikrlash) · `multi-miya.md` (ko'p nuqtai nazar) · `ildiz-sabab.md` (xato tahlili) · `skaner-test.md` (skaner va barcha tomonlama test).

Halol izoh: skill chuqur fikrlash rejimini platforma sozlamasi sifatida yoqa olmaydi. U agentni shu tartibga majburlaydi; kengaytirilgan fikrlash (extended thinking) bor bo'lsa, uni o'zingiz yoqing.
Yangi yo'nalish qo'shish uchun shu papkaga `nom.md` yozing: Qo'shimcha savollar, Nimani qidirish, "Jonli" mezon, Xavfsizlik.
