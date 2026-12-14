# DAM — Grile Examen Android

Site static de exersare tip grilă pentru examenul la **Dezvoltare aplicații mobile**
(DMA01–DMA09), construit pe scheletul master Gen3 din `site-uri-grile\_sablon-master\`
(local, nepublicat împreună cu acest repo).

- Live: https://firedmosquito831.github.io/dam-grile/
- Motor: copia SGBD@main (`index.html`, CDN React+Babel, fără build) — moduri Exam/Practice,
  anti-repetare pe `localStorage`, sesiuni reluabile, scoring /5 cu penalizare, multi-corect,
  RO/EN din `data/config.json`, paginile `answers.html` (căutare) și `materials.html`.

## Conținut

- `sets/oficiale.json` — 130 întrebări oficiale (din cele 132, după deduplicare)
- `sets/generate.json` — 344 întrebări generate
- `sets/complet.json` — 474 (oficiale + generate, unice)
- `sets_en/` — oglindă EN identică (sursa `android_quiz_all_in_one.html` e integral în engleză;
  nu există variantă RO în sursă, deci nu am inventat traduceri)
- `materials/` — cursurile DMA01–DMA09 + sinteza/conceptele/cheatsheet-ul/glosarul proprii
- `scripts/` — toolkit-ul de extragere (vezi `INSTRUCTIUNI.html` §4)

Sursa brută (`in-import/`) nu se publică (`.gitignore`).
