"""Extractor din IMAGINI (capturi de grile): OCR + parsare + legare imagini.

Flux: fiecare imagine -> OCR (RapidOCR -> EasyOCR) -> text -> parse_best.
Imaginile originale se copiaza in assets/<set>/ si se LEAGA pe intrebarile
gasite in ele prin `images: [{src, alt}]` (text-only sau imagine-only variantele
raman cu `text: ""` — motorul le afiseaza din imagine).

Usage:
  python -I -X utf8 extrage_imagini.py <img1.png> [img2.jpg ...] <out.json>
                     --assets-dir assets --set <id> [--dpi-scale 2] [--source-label et]
  # director intreg: --dir <folder>
"""
import argparse, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ocr'))
sys.stdout.reconfigure(encoding='utf-8')
from _common import dedupe, parse_best

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inputs', nargs='+', help='imagini sau director (ultimul argument NU, doar fisiere)')
    ap.add_argument('--out', required=True)
    ap.add_argument('--assets-dir', default='assets')
    ap.add_argument('--set', default='set')
    ap.add_argument('--dir', default=None, help='director de imagini (in loc de fisiere directe)')
    ap.add_argument('--source-label', default=None)
    a = ap.parse_args()
    files = []
    if a.dir:
        for f in sorted(os.listdir(a.dir)):
            if os.path.splitext(f)[1].lower() in ('.png','.jpg','.jpeg','.webp','.bmp','.tif','.tiff'):
                files.append(os.path.join(a.dir, f))
    else:
        files = list(a.inputs)
    if not files: raise SystemExit('Nicio imagine.')
    from ocr_engine import ocr_image
    assets_dir = os.path.join(a.assets_dir, a.set)
    os.makedirs(assets_dir, exist_ok=True)
    all_qs, next_id = [], 1
    for fp in files:
        stem = re.sub(r'[^A-Za-z0-9_-]+', '_', os.path.splitext(os.path.basename(fp))[0])[:40] or 'img'
        dest = os.path.join(assets_dir, stem + os.path.splitext(fp)[1].lower())
        shutil.copyfile(fp, dest)
        src = f'assets/{a.set}/{os.path.basename(dest)}'
        _lines, text = ocr_image(fp, lang='ro')
        qs, fmt = parse_best(text)
        if not qs:
            # Fallback onest: intrebari numerotate cu variante, FARA corecte (nu inventam raspunsuri).
            # parse_numbered_marked cere marcare 'corect' in linie; aici ocolim filtrul
            # si pastram intrebarile cu >=2 variante, marcate pentru completare manuala.
            import re as _re
            raw = []
            # Ramura 'Question 1:' (formatul capturilor englezesti) + numerotat '1.'
            qm = list(_re.finditer(r'(?m)^\s*Question\s+(\d+)\s*[:\.]\s*(.*)$', text))
            if qm:
                for idx, m in enumerate(qm):
                    body = text[m.start():(qm[idx+1].start() if idx+1 < len(qm) else len(text))]
                    opts = []
                    qlines = [m.group(2).strip()] if m.group(2).strip() else []
                    for line in body.splitlines()[1:]:
                        mm = _re.match(r'^\s*([A-Za-z])\)\s*(.*)$', line)
                        if mm: opts.append({'text': mm.group(2).strip(), 'isCorrect': False})
                        elif line.strip() and not opts: qlines.append(line.strip())
                    if len(opts) >= 2:
                        raw.append({'id': int(m.group(1)), 'question': ' '.join(qlines), 'answers': opts,
                                    'source': 'OCR fara cheie — corect de completat manual'})
                qs = raw
                if qs: fmt = 'OCR Question N (fara cheie)'
            parts = _re.split(r'(?m)^\s*(\d+)[\.\)]\s+', text) if not raw else []
            for i in range(1, len(parts)-1, 2):
                body = parts[i+1]
                opts = []
                for line in body.splitlines():
                    mm = _re.match(r'^\s*([A-Za-z])\)\s*(.*)$', line)
                    if mm: opts.append({'text': mm.group(2).strip(), 'isCorrect': False})
                if len(opts) < 2: continue
                qlines = []
                for line in body.splitlines():
                    if _re.match(r'^\s*([A-Za-z])\)\s*', line): break
                    if line.strip(): qlines.append(line.strip())
                raw.append({'id': int(parts[i]), 'question': ' '.join(qlines), 'answers': opts,
                            'source': 'OCR fara cheie — corect de completat manual'})
            qs = raw
            if qs: fmt = 'OCR (fara cheie, corecte de completat)'
        for q in qs:
            q['id'] = next_id; next_id += 1
            q['images'] = [{'src': src, 'alt': f'Captura {os.path.basename(fp)}'}]
            if a.source_label: q['source'] = a.source_label
            all_qs.append(q)
        print(f'{os.path.basename(fp)}: OCR {len(text)} chars -> {len(qs)} intrebari ({fmt})')
    all_qs, dups = dedupe(all_qs)
    json.dump(all_qs, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'OK: {len(all_qs)} intrebari, {dups} duplicate -> {a.out} | assets: {assets_dir}')

if __name__ == '__main__':
    main()
