"""Pipeline unic de extragere — detecteaza tipul sursei si ruteaza.

  .docx        -> extrage_docx.py (marcaje highlight/color/bold + text)
  .pdf         -> extrage_pdf.py (nativ sau OCR daca scanat)
  .xlsx/.csv   -> extrage_xlsx.py (blocuri ISF / plat / text)
  .txt/.md     -> _common.parse_best direct
  .html        -> extrage_html_pool.py (const POOL) sau parse_best pe text
  .png/.jpg..  -> extrage_imagini.py logic (OCR + legare imagine)
  .pptx        -> text (pptx) + parse_best

Usage:
  python -I -X utf8 pipeline.py <sursa> <out.json> [--assets-dir assets] [--set <id>]
                     [--color-correct 31708F] [--source-label et] [--dpi 200] [--no-ocr]
Iesirea e validata automat (subproces validare.py) daca exista in _tools.
"""
import argparse, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding='utf-8')

def run(script, args):
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, script)] + args,
                       capture_output=True, text=True)
    print(r.stdout.strip())
    if r.stderr.strip(): print('STDERR:', r.stderr.strip()[:600])
    return r.returncode

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('out')
    ap.add_argument('--assets-dir', default='assets')
    ap.add_argument('--set', default=None)
    ap.add_argument('--color-correct', default=None)
    ap.add_argument('--source-label', default=None)
    ap.add_argument('--dpi', type=int, default=200)
    ap.add_argument('--no-ocr', action='store_true')
    a = ap.parse_args()
    set_id = a.set or os.path.splitext(os.path.basename(a.src))[0].lower().replace(' ', '_')[:40]
    ext = os.path.splitext(a.src)[1].lower()
    extra = []
    rc = 0
    if ext == '.docx':
        args = [a.src, a.out, '--assets-dir', a.assets_dir, '--set', set_id]
        if a.color_correct: args += ['--color-correct', a.color_correct]
        if a.source_label: args += ['--source-label', a.source_label]
        rc = run('extrage_docx.py', args)
    elif ext == '.pdf':
        args = [a.src, a.out, '--assets-dir', a.assets_dir, '--set', set_id, '--dpi', str(a.dpi)]
        if a.no_ocr: args += ['--no-ocr']
        if a.source_label: args += ['--source-label', a.source_label]
        rc = run('extrage_pdf.py', args)
    elif ext in ('.xlsx', '.xlsm', '.csv'):
        args = [a.src, a.out]
        if a.source_label: args += ['--source-label', a.source_label]
        rc = run('extrage_xlsx.py', args)
    elif ext in ('.txt', '.md'):
        from _common import parse_best, dedupe
        text = open(a.src, encoding='utf-8', errors='ignore').read()
        qs, fmt = parse_best(text)
        qs, dups = dedupe(qs)
        json.dump(qs, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print(f'OK: {len(qs)} intrebari ({fmt}), {dups} duplicate -> {a.out}')
    elif ext in ('.html', '.htm'):
        rc = run('extrage_html_pool.py', [a.src, a.out])
    elif ext in ('.png', '.jpg', '.jpeg', '.webp', '.bmp', '.tif', '.tiff'):
        args = [a.src, '--out', a.out, '--assets-dir', a.assets_dir, '--set', set_id]
        if a.source_label: args += ['--source-label', a.source_label]
        rc = run('extrage_imagini.py', args)
    else:
        print(f'Extensie necunoscuta: {ext} — incearca _common.parse_best manual sau converteste in txt.')
        sys.exit(2)
    # validare automata
    val = os.path.join(os.path.dirname(HERE), 'validare.py')
    if os.path.exists(val) and os.path.exists(a.out):
        r = subprocess.run([sys.executable, '-I', '-X', 'utf8', val, a.out], capture_output=True, text=True)
        print(r.stdout.strip()[:1200])
        if r.returncode != 0:
            print('VALIDARE: ERORI (vezi mai sus) — nu publica setul asa.')
        else:
            print('VALIDARE: OK')
    sys.exit(rc)

if __name__ == '__main__':
    main()
