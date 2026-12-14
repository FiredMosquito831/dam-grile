"""Nucleu comun de extragere MCQ — pattern-uri si marcaje REALE din repo-urile tale.

Sursa pattern-urilor (verificate pe fisiere, 2026-12-14):
  - PEAG scripts/extract_peag_questions.py + extract_all_peag.py (Moodle, {.mark}, study-notes)
  - ISF 'Extract questions and answers from excel.py' (marcaj *)
  - PDF/DOCX reale din gestionate/peag/docxs + ISF (probe directe)

Functii:
  clean_md(text)                 curata markdown/pandoc (bold, mark, img, html, nbsp)
  find_marks(...) / mark_correct(...)  marcaje text: (corect), **corect**, {.mark}, *, highlight-run
  Parsatori text (returneaza lista de intrebari in schema scheletului):
    parse_moodle(text)           **N** intrebare + 'Alegeți o opțiune:' + 'Răspunsul corect este:'
    parse_marked_paragraphs(text)  N. intrebare + paragrafe a. variante cu [.]{.mark} / (corect)
    parse_study_notes(text)      **N. intrebare** + linii - variante (fara corecte, isCorrect=false)
    parse_question_correct(text) 'Question N' + variante + 'Correct: a, c' (format TXT structuri)
    parse_numbered_marked(text)  1. intrebare + a) variante cu 'corect' in linie
  parse_best(text)               incearca in ordine, intoarce (intrebari, format)
  dedupe(questions)              dedupe pe primele 80 caractere (hibrid PEAG) + raporteaza
"""
import re

def clean_md(t):
    t = re.sub(r'!\[.*?\]\(.*?\)', '', str(t or ''))
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)
    t = re.sub(r'\[(.+?)\]\{\.mark\}', r'\1', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = t.replace('&nbsp;', ' ')
    t = t.replace('\xad', '')
    return re.sub(r'\s+', ' ', t).strip()

def _norm_key(s):
    return re.sub(r'\s+', ' ', str(s or '')).strip().lower()

def mark_correct(text, raw_line=''):
    """True daca varianta e marcata corecta (textual)."""
    s = str(raw_line or text or '')
    if '{.mark}' in s:
        return True
    if re.search(r'\(\s*[^)]*(corect|CORECT)[^)]*\)', s, re.I) and not re.search(r'incorect', s, re.I):
        return True
    if re.search(r'\*\*[^*]*(corect|CORECT)[^*]*\*\*', s, re.I):
        return True
    return False

def _opt_clean(raw, marked=False):
    t = clean_md(raw)
    t = re.sub(r'\(\s*[^)]*(corect|CORECT)[^)]*\)\s*\.?\s*$', '', t, flags=re.I).strip()
    t = t.rstrip('.').strip() if False else t
    return t

def parse_moodle(text):
    if not text: return []
    # Blocurile trebuie limitate la urmatoarea intrebare, altfel variantele se amesteca
    # (bug gasit pe raspunsuri_peag.docx: parse brut dadea 100+ variante pe un bloc).
    parts1 = re.split(r'\*\*(\d+)\*\*\s*intrebare', text)
    parts2 = re.split(r'\*\*(\d+)\*\*\s*[îÎ]ntrebare', text)
    def _blocks(parts):
        out = []
        for i in range(1, len(parts), 2):
            out.append(parts[i+1] if i+1 < len(parts) else '')
        return out
    blocks = _blocks(parts1) + _blocks(parts2)
    out = []
    for block in blocks:
        m = re.search(r'(.*?)\n+\s*Alegeți o opțiune\s*:', block, re.S)
        if not m: continue
        q_raw = m.group(1)
        q_raw = re.sub(r'(?:Corect|Incorect)\s*\n+', '\n', q_raw)
        q_raw = re.sub(r'Marcat [\d,]+ din [\d,]+\s*\n+', '\n', q_raw)
        q_raw = re.sub(r'[ÎÎ]ntrebare cu flag\s*\n+', '', q_raw)
        q_raw = re.sub(r'Textul întrebării\s*\n+', '', q_raw)
        q_text = clean_md(q_raw)
        if len(q_text) < 10: continue
        ans_pat = re.compile(r'([a-eA-E])\.?\.\s+([^\n]+)')
        matches = ans_pat.findall(block)
        cm = re.search(r'Răspunsul corect este:\s*(.+?)(?:\n|$)', block)
        correct_text = clean_md(cm.group(1)) if cm else ''
        answers = []
        for _letter, ans in matches:
            ac = clean_md(ans)
            if not ac: continue
            al, cl = ac.lower().rstrip(), correct_text.lower().rstrip()
            ic = bool(cl) and (al == cl or (cl and al.startswith(cl)) or (al and cl.startswith(al)))
            answers.append({'text': ac, 'isCorrect': ic})
        if len(answers) >= 2 and any(a['isCorrect'] for a in answers):
            out.append({'id': len(out)+1, 'question': q_text, 'answers': answers})
    return out

def parse_marked_paragraphs(text):
    if not text: return []
    paragraphs = re.split(r'\n\n+', text)
    out, i = [], 0
    while i < len(paragraphs):
        para = paragraphs[i].strip()
        qm = re.match(r'^(\d+)\\\.\s*(.*)', para, re.S) or re.match(r'^(\d+)\.\s*(.*)', para, re.S)
        if not qm:
            i += 1; continue
        q_text = clean_md(qm.group(2))
        answers, j = [], i + 1
        while j < len(paragraphs):
            ap = paragraphs[j].strip()
            am = (re.match(r'^([a-eA-E])\\\.\s*(.*)', ap, re.S)
                  or re.match(r'^([a-eA-E])\.\s*(.*)', ap, re.S)
                  or re.match(r'^\s*\[([a-eA-E])\.\s*(.+?)\]\{\.mark\}$', ap, re.S))
            if not am: break
            at = _opt_clean(am.group(2))
            if at: answers.append({'text': at, 'isCorrect': mark_correct(at, paragraphs[j])})
            j += 1
        if len(answers) >= 2 and any(a['isCorrect'] for a in answers) and len(q_text) >= 5:
            out.append({'id': len(out)+1, 'question': q_text, 'answers': answers})
        i = j if j > i + 1 else i + 1
    return out

def parse_study_notes(text):
    if not text: return []
    blocks = re.split(r'\*\*(\d+[\.)]\s+[^*]+)\*\*', text)
    out = []
    i = 1
    while i + 1 < len(blocks):
        header, following = blocks[i], blocks[i+1]
        q_text = re.sub(r'\d+[\.)]\s*', '', header).strip()
        q_text = re.sub(r'\s*\([\d,\s]+\s*rasp[^\)]*\)', '', q_text)
        q_text = clean_md(q_text)
        if len(q_text) >= 5:
            opts = re.findall(r'^[-•]\s+(.+)$', following, re.M)
            answers = [{'text': clean_md(o), 'isCorrect': mark_correct(o, o)} for o in opts if clean_md(o)]
            answers = [a for a in answers if a['text']]
            if len(answers) >= 2:
                out.append({'id': len(out)+1, 'question': q_text, 'answers': answers})
        i += 2
    return out

def parse_question_correct(text):
    if not text: return []
    matches = list(re.finditer(r'^\s*Question\s+(\d+)\b.*$', text, re.M | re.I))
    out = []
    for idx, m in enumerate(matches):
        body = text[m.end():(matches[idx+1].start() if idx+1 < len(matches) else len(text))]
        lines = [l for l in body.splitlines() if l.strip()]
        ci = next((k for k, l in enumerate(lines) if re.match(r'\s*Correct\s*:', l, re.I)), None)
        if ci is None: continue
        toks = [t.lower() for t in re.findall(r'\b([A-Za-z]|\d+)\b', lines[ci].split(':', 1)[1])]
        if not toks: continue
        opts, qlines, started = [], [], False
        for l in lines[:ci]:
            mm = re.match(r'^\s*([A-Za-z])\)\s*(.*)$', l) or re.match(r'^\s*(\d+)[\.\)]\s*(.*)$', l)
            if mm:
                started = True
                opts.append({'key': mm.group(1).lower(), 'text': mm.group(2).strip()})
            elif started and opts:
                opts[-1]['text'] += ' ' + l.strip()
            else:
                qlines.append(l.strip())
        if len(opts) < 2: continue
        answers = [{'text': o['text'], 'isCorrect': (o['key'] in toks)} for o in opts]
        if not any(a['isCorrect'] for a in answers): continue
        out.append({'id': int(m.group(1)), 'question': clean_md(' '.join(qlines)), 'answers': answers})
    return out

def parse_numbered_marked(text):
    if not text: return []
    parts = re.split(r'(?m)^\s*(\d+)[\.\)]\s+', text)
    out = []
    for i in range(1, len(parts)-1, 2):
        body = parts[i+1]
        lines = body.splitlines()
        opts, qlines = [], []
        for l in lines:
            mm = re.match(r'^\s*([A-Za-z])\)\s*(.*)$', l)
            if mm: opts.append({'key': mm.group(1).lower(), 'text': mm.group(2).strip(), 'raw': l})
        if len(opts) < 2: continue
        for l in lines:
            if re.match(r'^\s*([A-Za-z])\)\s*', l): break
            qlines.append(l.strip())
        answers = []
        for o in opts:
            is_c = mark_correct(o['text'], o['raw']) or (bool(re.search(r'\b(corect|correct)\b', o['raw'], re.I)) and not re.search(r'incorect', o['raw'], re.I))
            answers.append({'text': _opt_clean(o['text']), 'isCorrect': bool(is_c)})
        if not any(a['isCorrect'] for a in answers): continue
        out.append({'id': int(parts[i]), 'question': clean_md(' '.join(x for x in qlines if x)), 'answers': answers})
    return out

PARSERS = [
    ('moodle (**N** intrebare)', parse_moodle),
    ('marcate ({.mark}/(corect))', parse_marked_paragraphs),
    ('Question N / Correct:', parse_question_correct),
    ('numerotat + marcat', parse_numbered_marked),
    ('study-notes (fara corecte)', parse_study_notes),
]

def parse_best(text):
    best, best_name, best_n = [], '-', -1
    for name, fn in PARSERS:
        try: qs = fn(text or '')
        except Exception: qs = []
        if len(qs) > best_n:
            best, best_name, best_n = qs, name, len(qs)
    return best, best_name

def dedupe(questions):
    seen, out, dups = set(), [], 0
    for q in questions:
        k = _norm_key(q.get('question'))[:80]
        if k in seen:
            dups += 1; continue
        seen.add(k); out.append(q)
    return out, dups
