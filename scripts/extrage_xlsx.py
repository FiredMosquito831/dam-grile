"""Extractor XLSX generalizat (inlocuieste scriptul ISF hardcodat).

Formate suportate:
 A) Blocuri ISF (3 randuri/intrebare): rand i: [id, intrebare, raspuns1],
    i+1: [ , , raspuns2], i+2: [ , , raspuns3]; '*' in text = corect.
    (detectat automat: coloana 3 cu '*' + coloanele 1-2 pe primul rand din bloc)
 B) Tabel plat: header (id|question|answer|correct...) SAU coloane
    [intrebare, varianta A, varianta B, ..., corect] — corect = litera/numar sau randul.
 C) Text liber rand cu rand (fallback prin _common.parse_best).

Usage:
  python -I -X utf8 extrage_xlsx.py <fis.xlsx|.csv> <out.json> [--sheet Nume] [--source-label et]
"""
import argparse, csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
from _common import dedupe, parse_best

def load_rows(path, sheet=None):
    if path.lower().endswith('.csv'):
        with open(path, encoding='utf-8', errors='ignore', newline='') as f:
            return [[c.strip() for c in r] for r in csv.reader(f)]
    from openpyxl import load_workbook
    wb = load_workbook(path, data_only=True, read_only=True)
    ws = wb[sheet] if sheet else wb.active
    rows = []
    for row in ws.iter_rows(values_only=True):
        rows.append(['' if c is None else str(c).strip() for c in row])
    return rows

def try_block(rows):
    # Format A: blocuri de 3, coloana raspuns = a 3-a ne-goala; detectie: '*' prezent
    if not any('*' in (c or '') for r in rows[:60] for c in r): return None
    qs, i = [], 0
    while i < len(rows):
        r = rows[i]
        cells = [c for c in r]
        nonempty = [c for c in cells if c]
        if len(nonempty) < 2: i += 1; continue
        qid = cells[0] if cells else ''
        qtext = cells[1] if len(cells) > 1 else ''
        if not qtext: i += 1; continue
        answers, j = [], i
        while j < len(rows) and len(answers) < 8:
            rr = rows[j]
            # raspunsul e ultima celula ne-goala a randului (ISF: col3)
            cand = next((c for c in reversed(rr) if c), '')
            if j > i and (rr[0] if rr else '') and (rr[1] if len(rr) > 1 else ''):
                break
            if cand and cand != qtext:
                is_c = '*' in cand
                answers.append({'text': cand.replace('*', '').strip(), 'isCorrect': is_c})
            j += 1
            if j > i and len(answers) >= 2 and j < len(rows) and rows[j] and rows[j][0] and len(rows[j]) > 1 and rows[j][1]:
                break
        if len(answers) >= 2:
            try: qid_v = int(float(qid)) if str(qid).replace('.','',1).isdigit() else qid
            except Exception: qid_v = qid
            qs.append({'id': qid_v, 'question': qtext, 'answers': answers})
            i = j
        else:
            i += 1
    return qs or None

def try_flat(rows):
    if not rows: return None
    header = [c.strip().lower() for c in rows[0] if c.strip()]
    joined = ' '.join(header)
    def col(names, default=None):
        for ci, h in enumerate([c.strip().lower() for c in rows[0]]):
            if h in names: return ci
        return default
    iq = col({'intrebare','question','questions','text','intrebarea'})
    ia = col({'raspuns','answer','answers','varianta','option','correct_answer','raspuns_corect'})
    ic = col({'corect','correct','iscorrect','is_correct'})
    qs = []
    if iq is not None and ia is not None:
        for r in rows[1:]:
            if iq >= len(r) or not r[iq]: continue
            answers = [{'text': r[ia], 'isCorrect': bool(ic is not None and ic < len(r) and str(r[ic]).strip().lower() in ('1','true','da','x','*'))}]
            # variantele extra: coloanele urmatoare fara header cunoscut -> toate coloanele dupa ia
            for ci in range(ia+1, len(r)):
                if r[ci]: answers.append({'text': r[ci], 'isCorrect': False})
            if len(answers) >= 2: qs.append({'id': len(qs)+1, 'question': r[iq], 'answers': answers})
        return qs or None
    # fara header: [intrebare, A, B, C, ..., litera-corecta ca ultima celula]
    for r in rows:
        cells = [c for c in r if c and c.strip()]
        if len(cells) < 3: continue
        last = cells[-1].strip().lower()
        m = re.match(r'^([a-e])$', last)
        n = re.match(r'^(\d)$', last)
        if m:
            idx = ord(m.group(1)) - 97
            opts = cells[1:-1]
        elif n:
            idx = int(n.group(1)) - 1
            opts = cells[1:-1]
        else:
            continue
        if 0 <= idx < len(opts):
            qs.append({'id': len(qs)+1, 'question': cells[0],
                       'answers': [{'text': o, 'isCorrect': (k == idx)} for k, o in enumerate(opts)]})
    return qs or None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('doc'); ap.add_argument('out')
    ap.add_argument('--sheet', default=None)
    ap.add_argument('--source-label', default=None)
    a = ap.parse_args()
    rows = load_rows(a.doc, a.sheet)
    qs = try_block(rows) or try_flat(rows)
    fmt = 'blocuri ISF (*)' if qs else 'plat'
    if not qs:
        text = '\n'.join(' | '.join(c for c in r if c) for r in rows)
        qs, fmt = parse_best(text)
    qs, dups = dedupe(qs or [])
    for idx, q in enumerate(qs, 1):
        q['id'] = idx  # renumerotare dupa dedupe (id-urile sursa se pot repeta)
        if a.source_label: q['source'] = a.source_label
    json.dump(qs, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'OK: {len(qs)} intrebari ({fmt}), {dups} duplicate -> {a.out}')

if __name__ == '__main__':
    main()
