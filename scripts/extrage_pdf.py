"""Extractor PDF complet: text nativ -> OCR (daca scanat) -> parsare.

Flux:
  1. fitz extrage text + imagini (assets/<set>/, PNG).
  2. Daca textul e sarac (<200 chars/pagina medie) => OCR pe pagini randate
     (RapidOCR -> EasyOCR, vezi ..\\ocr\\ocr_engine.py).
  3. Parsare cu _common.parse_best (Moodle/marcate/Question N/numerotat/study-notes).
  4. Imaginile exportate se LEAGA de intrebari dupa pagina (daca formatul o permite:
     intrebarea cunoaste pagina de origine doar la OCR; la text nativ, leaga manual).

Usage:
  python -I -X utf8 extrage_pdf.py <doc.pdf> <out.json> [--assets-dir assets] [--set <id>]
                     [--dpi 200] [--no-ocr] [--source-label et]
"""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ocr'))
sys.stdout.reconfigure(encoding='utf-8')
from _common import dedupe, parse_best

def pdf_native(path, assets_dir, set_id):
    import fitz
    doc = fitz.open(path)
    texts, page_imgs = [], {}
    os.makedirs(assets_dir, exist_ok=True)
    for pno, page in enumerate(doc, 1):
        texts.append(page.get_text())
        imgs = []
        for k, im in enumerate(page.get_images(full=True), 1):
            xref = im[0]
            try:
                pix = fitz.Pixmap(doc, xref)
                if pix.n > 4: pix = fitz.Pixmap(fitz.csRGB, pix)
                fn = f'{set_id}_p{pno}_{k:02d}.png'
                pix.save(os.path.join(assets_dir, fn))
                imgs.append({'src': f'assets/{set_id}/{fn}', 'alt': f'Pagina {pno}, imaginea {k}', 'page': pno})
            except Exception as e:
                print('  WARN imagine sarita:', e)
        if imgs: page_imgs[pno] = imgs
    return '\n'.join(texts), page_imgs, len(doc)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('doc'); ap.add_argument('out')
    ap.add_argument('--assets-dir', default='assets')
    ap.add_argument('--set', default='set')
    ap.add_argument('--dpi', type=int, default=200)
    ap.add_argument('--no-ocr', action='store_true')
    ap.add_argument('--source-label', default=None)
    a = ap.parse_args()
    assets_dir = os.path.join(a.assets_dir, a.set)
    text, page_imgs, npages = pdf_native(a.doc, assets_dir, a.set)
    per_page = len(text.strip()) / max(1, npages)
    print(f'PDF nativ: {len(text)} chars, ~{per_page:.0f}/pagina, {sum(len(v) for v in page_imgs.values())} imagini, {npages} pagini')
    if per_page < 200 and not a.no_ocr:
        print('Text sarac -> OCR pe pagini (RapidOCR -> EasyOCR)...')
        from ocr_engine import ocr_pdf
        text = ocr_pdf(a.doc, dpi=a.dpi, lang='ro')
        print(f'OCR: {len(text)} chars')
    elif per_page < 200:
        print('ATENTIE: text sarac si --no-ocr setat; rezultatul probabil gol.')
    qs, fmt = parse_best(text)
    qs, dups = dedupe(qs)
    for idx, q in enumerate(qs, 1):
        q.setdefault('id', idx)
        if a.source_label: q['source'] = a.source_label
    json.dump(qs, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'OK: {len(qs)} intrebari ({fmt}), {dups} duplicate -> {a.out}')
    if page_imgs:
        print('Imagini exportate (leaga manual pe intrebari cu images):')
        for pno in sorted(page_imgs)[:10]:
            print(f'  p{pno}:', [i['src'] for i in page_imgs[pno]])

if __name__ == '__main__':
    main()
