# Schema seturilor de întrebări (schema.json, explicată)

Fișierul `SCHEMA.md` descrie contractul. Mașina-lizibil este `SCHEMA.json`
(aceeași structură ca în repo-urile SGBD/structuri — validatorul din `_tools`
verifică exact asta).

## Forma minimă (ce cere motorul, altfel întrebarea e sărită)

```json
[
  { "id": 1,
    "question": "Textul întrebării?",
    "answers": [
      { "text": "Varianta A", "isCorrect": false },
      { "text": "Varianta B", "isCorrect": true }
    ] }
]
```

- `answers` poate fi și obiect `{ "a": "text", "b": "text" }` **doar dacă**
  întrebarea are câmpul `correct: ["a", ...]` — motorul convertește singur.
- Minimul funcțional: ≥1 răspuns cu text nenul **și** ≥1 `isCorrect: true`
  (altfel întrebarea e eliminată la `processQuestions`). Valid selectorul cere
  ≥2 răspunsuri și ≥1 corect — vezi `validare.py`.
- `id`: număr sau șir; unic în set (recomandat).

## Câmpuri opționale (motorul le folosește / le tolerează)

| Câmp | Unde | Ce face |
|---|---|---|
| `images: [{src, alt}]` | pe întrebare și pe răspuns | imagine afișată; `src` relativ la rădăcina site-ului (ex. `assets/set/q01_01.png`) |
| `correct: [...]` | pe întrebare (doar format-legacy) | cheile corecte când `answers` e obiect |
| `category`, `sourceType`, `code`, `source`, `sourceFile` | pe întrebare | meta date pur informative — motorul le ignoră azi (viitor: filtre); păstrează-le, nu strică nimic |

## Regulile băncii (din analiza repo-urilor reale)

1. Un set = un fișier JSON listă, în `sets/` (RO) + oglindă `sets_en/` (EN).
2. Texte strict unice în interiorul setului program validatorul: `validare.py`.
3. Textul variantei: începe exact cu textul; prefixul `a)`/`b)` e șters de motor.
4. Multi-corect: marchează cu `isCorrect: true` toate variantele corecte.
5. Imaginile: copiază în `assets/<nume-set>/`, nume `q<id>_<nn>.png`.

## Validare

```powershell
python -I -X utf8 ..\_tools\validare.py sets\exemplu.json sets\exemplu.json
# sau din rădăcina site-urilor:
python -I -X utf8 _tools\validare.py _sablon-master\sets\exemplu.json
```
