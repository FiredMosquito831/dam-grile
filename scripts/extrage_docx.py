"""Extractor DOCX avansat — marcaje REALE din docx-urile tale, nu doar text.

Marcaje suportate (probe 2026-12-14 pe gestionate/peag/docxs + ISF):
  - w:highlight = green/yellow pe ORICARE run al paragrafului -> isCorrect
    (in quzzies highlight-ul verde e pe run separat cu textul variantei)
  - 'Raspunsul corect este: X' (paragraf propriu, culoare 8A6D3B in raspunsuri_peag)
    -> potrivire fuzzy pe textul variantei (calea Moodle reala)
  - w:color (ex. 31708F) e CULOARE DE TEMA uniforma in docx-urile reale — NU e marcaj
    de corect. --color-correct exista doar ca optiune explicita, default OFF.
  - bold pe paragraf 'CAP. N'           -> sectiune (_section), nu intrebare
  - 'Raspuns A; / Raspuns D' standalone  -> raspuns-cheie pentru intrebarea urmatoare/precedenta
  - imagini word/media/*                 -> export in assets/<set>/ (WMF separat, vezi conversie)
Formate text deduse din paragrafele DOCX (dupa liniile cu marcaje scoase):
  raspunsuri_peag.docx : **[N]** + text + 'Alegeți o opțiune:' + a. ... (Moodle)
  PEAG quzzies.docx    : N. intrebare + paragrafe a. variante cu highlight verde
  Grile.docx           : text inline + 'Alegeți o opțiune:' (paragrafe lungi)
  PEAG GRILE/Exam.docx : **N. intrebare** + variante '-' (study-notes, fara corecte)

Usage:
  python -I -X utf8 extrage_docx.py <doc.docx> <out.json> [--assets-dir assets] [--set <id>]
                     [--color-correct 31708F] [--source-label eticheta]
Note: nu modifica docx-ul sursa; scrie doar out.json + assets/.
"""
import argparse, json, os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
from _common import clean_md, dedupe, parse_best, mark_correct

FALLBACK_COLORS = {'31708F'}  # albastru inchis intalnit in raspunsuri_peag/quzzies — folosit doar cu --color-correct

def run_flags(paragraph):
    flags = []
    for r in paragraph.runs:
        hl = None
        try:
            hl = r.font.highlight_color
        except Exception:
            pass
        col = None
        try:
            c = r.font.color
            col = str(c.rgb) if c is not None and c.rgb is not None else None
        except Exception:
            pass
        flags.append({'text': r.text or '', 'bold': bool(r.bold), 'highlight': str(hl) if hl else None, 'color': col})
    return flags

def is_correct_run(f, color_correct):
    hl = (f.get('highlight') or '').lower()
    if hl in ('green', 'yellow'):
        return True
    if color_correct and (f.get('color') or '').upper() == color_correct.upper():
        return True
    return False

def extract_docx(path, assets_dir=None, set_id='set', color_correct=None):
    from docx import Document
    doc = Document(path)
    paragraphs = []  # (text, flags, is_section, answer_key_for_next)
    pending_key = None
    for p in doc.paragraphs:
        text = (p.text or '').strip()
        if not text:
            continue
        flags = run_flags(p)
        m = re.match(r'^\s*Raspuns\s+([A-Za-z])\s*;?\s*$', text, re.I)
        if m:
            pending_key = m.group(1).lower()
            continue
        is_section = bool(re.match(r'^\s*CAP\.\s*\d+', text, re.I)) or (len(text) < 40 and any(f['bold'] for f in flags) and re.search(r'^\s*[A-ZĂÂÎȘȚ0-9]', text) and not re.match(r'^\d+\.', text))
        paragraphs.append({'text': text, 'flags': flags, 'section': is_section, 'pending_key': pending_key})
        # cheia se consuma la prima intrebare urmatoare (o pastram in lista ca marker intern)
        pending_key = pending_key  # lasam; parserul de mai jos o foloseste o singura data
    # export imagini
    images = []
    if assets_dir:
        os.makedirs(assets_dir, exist_ok=True)
        try:
            z = zipfile.ZipFile(path)
            for n in z.namelist():
                if n.startswith('word/media/') and not n.endswith('/'):
                    fn = os.path.basename(n)
                    open(os.path.join(assets_dir, fn), 'wb').write(z.read(n))
                    images.append(fn)
        except Exception as e:
            print('  WARN imagini neextrase:', e)
    return paragraphs, doc, images

KEY_RE = re.compile(r'^\s*(?:Raspuns|RAspuns|Răspuns)\s*:?\s*(.+?)\s*;?\s*$', re.I)

def _parse_key_letters(spec):
    """'A', 'A sau C', 'B sau E', '3 4 7 9', 'posibil A' -> set litere/numere."""
    s = spec.lower()
    toks = re.findall(r'\b([a-e]|\d+)\b', s)
    return set(toks)

VAR_RE = re.compile(r'^\s*([a-eA-E])[\.\)]\s*(.*)$', re.S)
NUMQ_RE = re.compile(r'^\s*(\d+)\\\.\s*(.*)$', re.S)
NUMQ2_RE = re.compile(r'^\s*(\d+)\.\s*(.*)$', re.S)
MOODLE_Q_RE = re.compile(r'^\s*(\d+)\s+(intrebare|întrebare)\s*$', re.I)
NOISE_RE = re.compile(r'^(Corect|Incorect|Marc[aă]t\b.*|Întrebare cu flag|Textul întrebării|Feedback|Fara raspuns)\s*$', re.I)

def _classify(item):
    text = item['text']
    if item['section']: return 'section'
    if re.match(r'^\s*Răspunsul corect este:', text): return 'answerline'
    if KEY_RE.match(text) or re.match(r'^\s*Posibil\s*:?\s*\S', text, re.I): return 'key'
    if NOISE_RE.match(text): return 'noise'
    if text.startswith('Alegeți o opțiune'): return ' directly'
    if VAR_RE.match(text): return 'variant'
    if NUMQ_RE.match(text) or NUMQ2_RE.match(text) or MOODLE_Q_RE.match(text): return 'title'
    return 'gettext'

def build_marked(paragraphs, color_correct=None, set_id='set'):
    """Parser de flux DOCX: titlu -> variante consecutive -> (cheie|answerline)* -> urmatorul titlu.

    Acopera structurile reale probate:
      raspunsuri_peag: 'N intrebare' + zgomot + text + 'Alegeți...' + a..e + 'Răspunsul corect este:'
      quzzies:         'CAP. n' + titlu + variante intercalate singulare + marcaje highlight/(corect)
      Grile:           chei 'Raspuns X' inainte/dupa + 'Alegeți...' + variante
      study:           'N. titlu' + variante '-' (fara corecte, ies cu isCorrect=false)
    Variante inline in acelasi paragraf-titlu ('...: a. ... b. ...') sunt sparte explicit.
    """
    questions, cur_q, cur_ans, section = [], None, [], None
    def flush():
        nonlocal cur_q, cur_ans
        if cur_q and len(cur_ans) >= 2:
            questions.append({'id': len(questions) + 1, 'question': cur_q, 'answers': list(cur_ans),
                              **({'_section': section} if section else {})})
        cur_q, cur_ans = None, []

    def split_inline(text):
        """'Intrebare...: a. X b. Y c. Z' -> (titlu, [variante raw]) sau None."""
        m = re.search(r'\s+([a-e])[\.\)]\s+', text)
        if not m: return None
        head, tail = text[:m.start()].strip(' :'), text[m.start():].strip()
        parts = re.split(r'\s+(?=[a-e][\.\)]\s+)', tail)
        if len(parts) < 2: return None
        return head, parts

    def add_variant(raw_text, flags):
        mm = VAR_RE.match(raw_text.strip())
        vraw = mm.group(2) if mm else raw_text
        vtext = clean_md(vraw)
        correct = any(is_correct_run(f, color_correct) for f in (flags or [])) or mark_correct(vtext, raw_text)
        if vtext:
            cur_ans.append({'text': vtext, 'isCorrect': bool(correct)})

    for item in paragraphs:
        text = item['text']
        kind = _classify(item)
        if kind == 'section':
            flush(); section = clean_md(text); continue
        if kind == ' directly':
            continue
        if kind == 'noise':
            continue
        if kind == 'answerline':
            m = re.match(r'^\s*Răspunsul corect este:\s*(.+)$', text)
            if m and cur_ans:
                ct = clean_md(m.group(1)).lower().rstrip()
                for ans in cur_ans:
                    al = ans['text'].lower().rstrip()
                    if ct and (al == ct or al.startswith(ct) or ct.startswith(al)):
                        ans['isCorrect'] = True
            continue
        if kind == 'key':
            km = KEY_RE.match(text) or re.match(r'^\s*Posibil\s*:?\s*(.+?)\s*$', text, re.I)
            toks = _parse_key_letters(km.group(1)) if km else set()
            if toks and cur_ans:
                for idx, ans in enumerate(cur_ans):
                    if chr(97 + idx) in toks or str(idx + 1) in toks:
                        ans['isCorrect'] = True
            continue
        if kind == 'variant':
            # variantele apartin intrebarii curente; daca nu exista, o creeaza din gol (se pierde la flush)
            add_variant(text, item.get('flags'))
            continue
        # title sau gettext
        sp = split_inline(text)
        if sp:
            flush()
            head, parts = sp
            cur_q = clean_md(head)
            for part in parts:
                add_variant(part, item.get('flags'))
            continue
        m_num = NUMQ_RE.match(text) or NUMQ2_RE.match(text)
        if MOODLE_Q_RE.match(text):
            flush()
            continue  # intrebarea reala urmeaza ca gettext
        if m_num and not VAR_RE.match(text):
            flush()
            cur_q = clean_md(m_num.group(2))
            continue
        # paragraf-titlu liber (quzzies/Grile): inchide anterioara daca avea variante
        if cur_ans:
            flush()
        cur_q = clean_md(text) if cur_q is None else (cur_q + ' ' + clean_md(text)).strip()
    flush()
    return questions

def build_from_tables(doc):
    """ISF: tabele [Nr | Intrebare | Varianta] repetate; '*' in varianta = corect."""
    qs, cur_id, cur_q, cur_ans = [], None, None, []
    def flush():
        nonlocal cur_id, cur_q, cur_ans
        if cur_q and len(cur_ans) >= 2:
            qs.append({'id': cur_id if cur_id is not None else len(qs)+1, 'question': cur_q, 'answers': list(cur_ans)})
        cur_id, cur_q, cur_ans = None, None, []
    for t in doc.tables:
        for row in t.rows:
            cells = [c.text.strip() for c in row.cells]
            if len(cells) < 3: continue
            nr, question, variant = cells[0], cells[1], cells[2]
            if not question or not variant: continue
            if question.lower().startswith('nr') or question.lower() == 'întrebare': continue
            if cur_q is None or question != cur_q:
                flush()
                cur_q = clean_md(question)
                try: cur_id = int(nr)
                except Exception: cur_id = len(qs)+1
            is_c = '*' in variant
            vtext = clean_md(variant.replace('*', ''))
            vtext = re.sub(r'^[a-e]\s*[\.\)]\s*', '', vtext)
            if vtext: cur_ans.append({'text': vtext, 'isCorrect': is_c})
    flush()
    return qs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('doc'); ap.add_argument('out')
    ap.add_argument('--assets-dir', default='assets')
    ap.add_argument('--set', default='set')
    ap.add_argument('--color-correct', default=None, help='hex culoare run = corect (ex. 31708F)')
    ap.add_argument('--source-label', default=None)
    a = ap.parse_args()
    assets_dir = os.path.join(a.assets_dir, a.set)
    paragraphs, doc, images = extract_docx(a.doc, assets_dir=assets_dir, set_id=a.set)
    marked = build_marked(paragraphs, color_correct=a.color_correct, set_id=a.set)
    table_qs = build_from_tables(doc) if doc.tables else []
    text_join = '\n\n'.join(p['text'] for p in paragraphs)
    text_qs, fmt = parse_best(text_join)
    if table_qs:
        marked = table_qs
        fmt = 'tabele DOCX (ISF *)'
    # alege varianta cu mai multe intrebari CU corecte; la egalitate prefera marcatele (mai precise)
    def score(qs): return (sum(1 for q in qs if any(x['isCorrect'] for x in q['answers'])), len(qs))
    use_marked = score(marked) >= score(text_qs)
    qs = marked if use_marked else text_qs
    qs, dups = dedupe(qs)
    for idx, q in enumerate(qs, 1):
        q['id'] = idx  # renumerotare dupa dedupe
        if a.source_label: q['source'] = a.source_label
    json.dump(qs, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    with_correct = sum(1 for q in qs if any(x['isCorrect'] for x in q['answers']))
    print(f'OK: {len(qs)} intrebari din {a.doc} ({fmt if not use_marked else "marcaje DOCX"}), '
          f'{with_correct} cu corecte, {dups} duplicate eliminate, {len(images)} imagini exportate -> {a.out}')
    if images:
        print('  imagini (leaga manual cu images/{src,alt}):', images[:8])

if __name__ == '__main__':
    main()
