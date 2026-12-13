#!/usr/bin/env python3
"""
محلّل مستودع LAVNDR120 — يقرأ كل ملف نصي ويكتب تقريراً مفصلاً (Markdown + JSON) لبناء/مراجعة الخلفية.
تشغيل:  python3 tools/analyze-repo.py <مجلد المستودع> --out reports [--backend path/to/Code.gs ...]
بلا مكتبات خارجية.
"""
import os, re, sys, json, argparse, collections

ap = argparse.ArgumentParser()
ap.add_argument('repo', nargs='?', default='.')
ap.add_argument('--out', default='reports')
ap.add_argument('--backend', action='append', default=[])
A = ap.parse_args()
ROOT = os.path.abspath(A.repo)
TEXT = ('.html', '.js', '.json', '.yml', '.yaml', '.py', '.md', '.txt', '.xml', '.gs', '.toml', '.css', '.webmanifest', '.gradle', '.java', '.kt')
SKIP_DIRS = {'.git', 'node_modules', 'reports'}
LIGHT_DIRS = ('insights', 'en')           # مقالات تسويقية: ملخص فقط
AR = re.compile(r'[\u0600-\u06FF]')
GENERIC = set('length map filter forEach find some every slice sort join push includes indexOf toFixed split trim replace toString toLowerCase concat reduce keys then catch json text style classList innerHTML textContent value href disabled checked onclick src id name className dataset appendChild remove add querySelector getElementById setItem getItem preventDefault stopPropagation target key'.split())
KW = set('if else for while return var let const function true false null undefined new typeof this async await try catch case default break continue in of class'.split())

def rd(p):
    try: return open(p, encoding='utf-8').read()
    except Exception:
        try: return open(p, encoding='utf-8', errors='replace').read()
        except Exception: return ''

files = []
for r, ds, fs in os.walk(ROOT):
    ds[:] = [d for d in ds if d not in SKIP_DIRS]
    for f in fs:
        p = os.path.join(r, f); rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
        files.append((rel, p))
files.sort()

def strip_tags(s):
    s = re.sub(r'<(script|style|svg)[^>]*>.*?</\1>', '', s, flags=re.S | re.I)
    s = re.sub(r'<br\s*/?>|</(p|li|h\d|div|td|tr|summary|button|label|span|a|option)>', '\n', s, flags=re.I)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'&nbsp;', ' ', s)
    return [re.sub(r'\s+', ' ', l).strip() for l in s.split('\n') if l.strip()]

def inline_js(rel, s):
    if rel.endswith('.js'): return s
    return '\n'.join(re.findall(r'<script(?![^>]*\bsrc=)(?![^>]*ld\+json)[^>]*>(.*?)</script>', s, re.S | re.I))

FACT = re.compile(r"(\$\s?\d|\d+\s?\$|دولار|مقعد|مقاعد|يوم|أيام|ساعة|ساعات|شهر|سنة|سنوي|120|1000|100%|36%|%|تلقائي|شرط|يشترط|لا يمكن|يجب|الحد|حد أقصى|مهلة|استرداد|إلغاء|رمز|OTP|بريد|إشعار|ينتهي|تنتهي|قسط|تقسيط|\d+\s?(days?|hours?|seats?|USD|per))")
ACTION_ARG = re.compile(r"action\s*[=:]\s*['\"`]?([a-z][a-z0-9_]{2,40})")
def helper_names(js):
    names = set()
    for m in re.finditer(r"(?:async\s+)?function\s+(\w+)\s*\(([^)]*)\)\s*\{", js):
        body = js[m.end():m.end() + 700]
        if re.search(r"WORKER_URL|workers\.dev|\?action=|action\s*:|BACK\b|\bB\s*\+", body) and re.search(r"fetch\(|XMLHttpRequest|script\.src", body): names.add(m.group(1))
    for m in re.finditer(r"const\s+(\w+)\s*=\s*(?:async\s*)?\(([^)]*)\)\s*=>", js):
        body = js[m.end():m.end() + 500]
        if re.search(r"WORKER_URL|\?action=", body) and re.search(r"fetch\(", body): names.add(m.group(1))
    return names

def calls_in(js):
    """يرجع [(سطر, action, params, fields, errors)]"""
    lines = js.split('\n'); hn = helper_names(js); out = []
    hrx = re.compile(r"\b(" + '|'.join(map(re.escape, hn)) + r")\(\s*[{]?\s*(?:action\s*:\s*)?['\"`]([a-z][a-z0-9_]{2,40})['\"`]") if hn else None
    for i, l in enumerate(lines):
        acts = set(ACTION_ARG.findall(l))
        if hrx: acts |= {m.group(2) for m in hrx.finditer(l)}
        acts = {a for a in acts if a not in ('none', 'null', 'true', 'false', 'action', 'builder', 'franchise')}
        if not acts: continue
        win = '\n'.join(lines[max(0, i - 1):i + 9])
        params = set(re.findall(r"[&?](\w+)=", win)) | set(re.findall(r"[{,]\s*(\w+)\s*:", win)) | set(re.findall(r"\bbody\.(\w+)", win))
        params = {p for p in params if p not in KW and p not in ('action', 'body', 'headers', 'method', 'callback', 'Authorization', 'error', 'shape', 'size', 'theme', 'locale', 'client_id') and p != 'action' and not p.isdigit() and len(p) < 30}
        vs = set()
        for j in range(max(0, i - 1), min(len(lines), i + 8)):
            vs |= set(re.findall(r"\b(\w+)\s*=\s*await\b", lines[j])) | set(re.findall(r"\.then\(\s*(?:function\s*)?\(?\s*(\w+)", lines[j]))
        vs -= {'res', 'resp', 'response', 'r'} if len(vs) > 1 else set()
        fields, errs = set(), set()
        for j in range(i, min(len(lines), i + 45)):
            for v in vs:
                for k in re.findall(r"\b" + re.escape(v) + r"\.(\w+)", lines[j]):
                    if k not in GENERIC: fields.add(k)
            for e in re.findall(r"\.(?:error|code|status)\s*={2,3}\s*['\"]?([\w\u0600-\u06FF]+)", lines[j]): errs.add(e)
        for a in acts: out.append((i + 1, a, sorted(params), sorted(fields), sorted(errs)))
    return out

def ui_inventory(s):
    items = {'buttons': [], 'inputs': [], 'selects': [], 'links': [], 'headings': []}
    for m in re.finditer(r"<(button|a)\b([^>]*)>(.*?)</\1>", s, re.S | re.I):
        tag, at, inner = m.groups(); txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', inner)).strip()[:70]
        oc = re.search(r"onclick=\"([^\"]{0,90})", at) or re.search(r"onclick='([^']{0,90})", at); idm = re.search(r"\bid=\"([^\"]+)", at); hr = re.search(r"href=\"([^\"]{0,100})", at)
        if tag.lower() == 'button': items['buttons'].append(' | '.join(x for x in [txt, ('#' + idm.group(1)) if idm else '', ('on:' + oc.group(1)) if oc else ''] if x))
        elif hr and not hr.group(1).startswith(('#', 'javascript')): items['links'].append((txt + ' → ' + hr.group(1))[:140])
    for m in re.finditer(r"<(input|textarea)\b([^>]*)>", s, re.I):
        at = m.group(2); g = lambda k: (re.search(k + r"=\"([^\"]*)", at) or [None, ''])[1]
        items['inputs'].append(' '.join(x for x in ['#' + g('id') if g('id') else '', 'type=' + (g('type') or 'text'), ('ph=' + g('placeholder')[:50]) if g('placeholder') else ''] if x))
    for m in re.finditer(r"<select\b([^>]*)>(.*?)</select>", s, re.S | re.I):
        idm = re.search(r"id=\"([^\"]+)", m.group(1)); opts = re.findall(r"<option[^>]*value=\"([^\"]*)\"", m.group(2))
        items['selects'].append(('#' + idm.group(1) if idm else '') + ' ' + ','.join(opts[:15]))
    for m in re.finditer(r"<h([1-3])[^>]*>(.*?)</h\1>", s, re.S | re.I):
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(2))).strip()
        if t: items['headings'].append('h' + m.group(1) + ' ' + t[:90])
    return {k: v[:60] if k != 'headings' else v[:40] for k, v in items.items()}

def js_facts(js):
    f = {}
    f['constants'] = sorted({(m.group(1) + ' = ' + m.group(2).strip())[:140] for m in re.finditer(r"^(?:const|var|let)\s+([A-Z][A-Z0-9_]{2,})\s*=\s*([^;\n]{1,200})", js, re.M)})[:60]
    f['storage'] = sorted(set(re.findall(r"(?:localStorage|sessionStorage)\.(?:get|set|remove)Item\(\s*['\"]([^'\"]+)", js)))
    f['url_params'] = sorted(set(re.findall(r"(?:searchParams|URLSearchParams\([^)]*\)|params|qs|sp)\.get\(\s*['\"](\w+)", js)))
    f['timers'] = sorted({m.group(0)[:90] for m in re.finditer(r"set(?:Interval|Timeout)\([^;]{0,120}?,\s*\d{3,}\)", js)})[:25]
    f['redirects'] = sorted({m for m in re.findall(r"location\.(?:href|replace|assign)\s*[=(]\s*['\"]([^'\"]+)", js)} | {m for m in re.findall(r"window\.open\(\s*['\"]([^'\"]+)", js)})
    f['states'] = [k for k, _ in collections.Counter(re.findall(r"(?:===|==|!==)\s*'([a-z_]{3,30})'", js)).most_common(60)]
    f['todos'] = sorted(set(re.findall(r"//\s*(?:TODO|FIXME|HACK|XXX)[: ]\s*(.{0,100})", js)))[:20]
    f['external_urls'] = sorted(set(re.findall(r"https?://[A-Za-z0-9.-]+\.[a-z]{2,}[^\s'\"`)<>]{0,60}", js)))[:30]
    return f

def facts_from_text(lines, limit=70):
    out, seen = [], set()
    for l in lines:
        if 18 < len(l) < 420 and FACT.search(l) and (AR.search(l) or re.search(r'[A-Za-z]{4}', l)):
            k = re.sub(r'\W+', '', l)[:50]
            if k in seen: continue
            seen.add(k); out.append(l[:360])
            if len(out) >= limit: break
    return out

def js_string_facts(js, limit=60):
    out, seen = [], set()
    for m in re.finditer(r"""(['"`])((?:(?!\1)[^\n\\]|\\.){25,320})\1""", js):
        t = m.group(2)
        if AR.search(t) and FACT.search(t):
            k = re.sub(r'\W+', '', t)[:50]
            if k in seen: continue
            seen.add(k); out.append(t[:300])
            if len(out) >= limit: break
    return out

report = {'files': {}, 'actions': {}, 'summary': {}}
md = []
actions = collections.defaultdict(lambda: {'pages': set(), 'params': set(), 'fields': set(), 'errors': set(), 'sites': []})

for rel, p in files:
    ext = os.path.splitext(rel)[1].lower(); size = os.path.getsize(p)
    top = rel.split('/')[0]; light = top in LIGHT_DIRS
    if ext not in TEXT:
        report['files'][rel] = {'kind': 'binary', 'size': size}; continue
    s = rd(p)
    info = {'size': size, 'lines': s.count('\n') + 1}
    if ext in ('.html', '.js'):
        js = inline_js(rel, s)
        if ext == '.html':
            info['title'] = (re.search(r'<title[^>]*>(.*?)</title>', s, re.S | re.I) or [None, ''])[1].strip()[:140]
            info['scripts_src'] = re.findall(r'<script[^>]+src="([^"]+)"', s)[:20]
            info['internal_links'] = sorted({h.split('#')[0].split('?')[0] for h in re.findall(r'href="([^"#:]+\.html[^"]*)"', s)})[:40]
        if not light:
            if ext == '.html': info['ui'] = ui_inventory(s); info['text_facts'] = facts_from_text(strip_tags(s))
            info['js'] = js_facts(js); info['js_string_facts'] = js_string_facts(js)
            cs = calls_in(js)
            info['backend_calls'] = [{'line': c[0], 'action': c[1], 'params': c[2], 'fields_read': c[3], 'errors_checked': c[4]} for c in cs]
            for line, a, pr, fl, er in cs:
                d = actions[a]; d['pages'].add(rel); d['params'] |= set(pr); d['fields'] |= set(fl); d['errors'] |= set(er); d['sites'].append(rel + ':' + str(line))
        else:
            info['headings'] = ui_inventory(s)['headings'][:12]; info['text_facts'] = facts_from_text(strip_tags(s), 12)
    elif ext in ('.yml', '.yaml'):
        info['name'] = (re.search(r'^name:\s*(.+)$', s, re.M) or [None, ''])[1]
        info['triggers'] = sorted(set(re.findall(r'^\s{0,2}(push|pull_request|workflow_dispatch|schedule|workflow_run|release):', s, re.M)) | set(re.findall(r"cron:\s*'([^']+)'", s)))
        info['secrets'] = sorted(set(re.findall(r'secrets\.(\w+)', s))); info['vars'] = sorted(set(re.findall(r'vars\.(\w+)', s)))
        info['inputs'] = sorted(set(re.findall(r'^\s{6,10}(\w+):\s*\n\s+(?:description|required|default)', s, re.M)))
        info['env_names'] = sorted(set(re.findall(r'^\s+([A-Z][A-Z0-9_]{2,}):', s, re.M)))[:30]
        info['urls'] = sorted(set(re.findall(r"https?://[^\s'\"`)<>]+", s)))[:25]
        info['runs_scripts'] = sorted(set(re.findall(r'python3?\s+([\w./-]+\.py)', s)))
    elif ext == '.py':
        info['functions'] = re.findall(r'^def (\w+)\(', s, re.M)[:40]
        info['env_vars'] = sorted(set(re.findall(r"environ(?:\.get)?\(?\[?\s*['\"](\w+)", s)))
        info['urls'] = sorted(set(re.findall(r"https?://[^\s'\"`)<>]+", s)))[:25]
        info['actions_mentioned'] = sorted(set(ACTION_ARG.findall(s)))
        info['text_facts'] = js_string_facts(s, 20)
    elif ext == '.json':
        try:
            j = json.loads(s)
            if isinstance(j, dict): info['top_keys'] = list(j.keys())[:40]
            elif isinstance(j, list): info['items'] = len(j)
        except Exception: info['note'] = 'invalid json'
    elif ext in ('.md', '.txt'):
        info['headings'] = re.findall(r'^#{1,3}\s+(.+)$', s, re.M)[:25]
        info['text_facts'] = facts_from_text(s.split('\n'), 25) if not light else []
    elif ext == '.gs':
        info['routes'] = sorted(set(re.findall(r'R\.(\w+)\s*=', s)))
    report['files'][rel] = info

# تغطية الخلفية
backends = list(A.backend)
for rel, p in files:
    if rel.endswith(('Code.gs', 'code.gs', 'market-core.gs.txt')) or (rel.endswith('.gs') and 'market' not in rel): backends.append(p)
have = set()
for b in backends:
    have |= set(re.findall(r'R\.(\w+)\s*=', rd(b))); have |= {'login'}
cov = None
called = sorted(actions)
if have:
    cov = {'backend_files': [os.path.relpath(b, ROOT) for b in backends], 'handlers': len(have), 'called_but_missing': [a for a in called if a not in have], 'handled_but_never_called': sorted(have - set(called))}
for a, d in actions.items():
    report['actions'][a] = {k: (sorted(v) if isinstance(v, set) else v[:25]) for k, v in d.items()}
report['summary'] = {'files': len(files), 'text_files': sum(1 for r, _ in files if os.path.splitext(r)[1].lower() in TEXT), 'actions_called': len(called), 'coverage': cov}

# ───── كتابة التقرير ─────
os.makedirs(A.out, exist_ok=True)
json.dump(report, open(os.path.join(A.out, 'REPO-ANALYSIS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
w = md.append
w('# تقرير تحليل المستودع (مولَّد آلياً) — الفهرس\nالملفات المرافقة: REPO-01-main-pages.md · REPO-02-market-pages.md · REPO-03-workflows-scripts-data.md · REPO-04-marketing-articles.md · REPO-ANALYSIS.json\n')
w('الملفات: %d (نصية %d) · الأوامر المستدعاة: %d\n' % (report['summary']['files'], report['summary']['text_files'], len(called)))
if cov:
    w('\n## تغطية الخلفية\n- ملفات الخلفية: %s\n- معالجات موجودة: %d\n- **مستدعاة من الصفحات وغير موجودة في الخلفية:** %s\n- موجودة في الخلفية ولا تستدعيها صفحة: %s\n' % (', '.join(cov['backend_files']), cov['handlers'], ', '.join(cov['called_but_missing']) or 'لا شيء', ', '.join(cov['handled_but_never_called']) or 'لا شيء'))
else:
    w('\n> لم يُعثر على ملف خلفية (Code.gs) داخل المستودع؛ أضف نسخة منه في backend/Code.gs ليظهر قسم التغطية.\n')
w('\n## فهرس الأوامر (action ← الصفحات ← المعاملات المحتملة ← الحقول المقروءة ← حالات الخطأ)\n')
for a in called:
    d = report['actions'][a]
    w('- **%s** ← %s\n  - params: %s\n  - fields: %s\n  - errors: %s' % (a, ', '.join(sorted({x.split(':')[0] for x in d['sites']})), ', '.join(d['params']) or '—', ', '.join(d['fields']) or '—', ', '.join(d['errors']) or '—'))
w('\n## المسارات والتنقل بين الصفحات\n')
for rel, i in report['files'].items():
    if i.get('internal_links') and rel.count('/') == 0 and not rel.startswith('market-') or (i.get('js') and i['js'].get('redirects')):
        red = (i.get('js') or {}).get('redirects') or []
        w('- %s → روابط: %s | توجيهات: %s' % (rel, ', '.join(i.get('internal_links', [])[:15]) or '—', ', '.join(red[:10]) or '—'))
GROUPS = collections.OrderedDict([('01-main-pages', []), ('02-market-pages', []), ('03-workflows-scripts-data', []), ('04-marketing-articles', [])])
def grp(rel):
    if rel.startswith(('insights/', 'en/')): return '04-marketing-articles'
    if rel.startswith('market-') or rel.startswith('apps-script') : return '02-market-pages'
    if rel.endswith(('.html', '.js')) and '/' not in rel: return '01-main-pages'
    return '03-workflows-scripts-data'
buf = None
def w(x): buf.append(x)
def block(rel, i):
    w('\n### ' + rel + '  (%s بايت، %s سطر)' % (i.get('size'), i.get('lines', '?')))
    if i.get('kind') == 'binary': return
    if i.get('title'): w('العنوان: ' + i['title'])
    ui = i.get('ui')
    if ui:
        for k, label in (('headings', 'العناوين'), ('buttons', 'الأزرار'), ('inputs', 'الحقول'), ('selects', 'القوائم'), ('links', 'الروابط')):
            if ui.get(k): w('**%s:**\n' % label + '\n'.join('- ' + x for x in ui[k]))
    elif i.get('headings') and isinstance(i['headings'], list): w('**العناوين:** ' + ' / '.join(str(x) for x in i['headings']))
    bc = i.get('backend_calls')
    if bc: w('**استدعاءات الخلفية:**\n' + '\n'.join('- L%d `%s` params=[%s] reads=[%s] errs=[%s]' % (c['line'], c['action'], ','.join(c['params']), ','.join(c['fields_read']), ','.join(c['errors_checked'])) for c in bc))
    js = i.get('js')
    if js:
        for k, label in (('constants', 'الثوابت'), ('storage', 'التخزين المحلي'), ('url_params', 'معاملات الرابط'), ('timers', 'المؤقتات'), ('redirects', 'التوجيهات'), ('states', 'الحالات المقارَنة'), ('todos', 'TODO'), ('external_urls', 'روابط خارجية')):
            if js.get(k): w('**%s:** ' % label + ('\n' + '\n'.join('- ' + x for x in js[k]) if k in ('constants', 'timers', 'todos') else ', '.join(js[k])))
    for k, label in (('text_facts', 'نصوص فيها أرقام/قواعد'), ('js_string_facts', 'نصوص الواجهة (JS) فيها أرقام/قواعد')):
        if i.get(k): w('**%s:**\n' % label + '\n'.join('- ' + x for x in i[k]))
    for k in ('triggers', 'secrets', 'vars', 'env_names', 'urls', 'runs_scripts', 'functions', 'env_vars', 'actions_mentioned', 'top_keys', 'routes', 'scripts_src'):
        if i.get(k): w('**%s:** %s' % (k, ', '.join(map(str, i[k]))))
order = lambda r: (0 if r in ('dashboard.html', 'admin.html', 'business.html', 'builder.html', 'index.html') else 1, r)
for rel in sorted(report['files'], key=order):
    g = grp(rel); GROUPS[g].append(rel)
for g, rels in GROUPS.items():
    buf = ['# %s — تفاصيل الملفات (%d ملفاً)\n' % (g, len(rels))]
    for rel in rels: block(rel, report['files'][rel])
    open(os.path.join(A.out, 'REPO-%s.md' % g), 'w', encoding='utf-8').write('\n'.join(buf) + '\n')
buf = md
open(os.path.join(A.out, 'REPO-00-INDEX.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
for f in sorted(os.listdir(A.out)): print('%-45s %6d KB' % (f, os.path.getsize(os.path.join(A.out, f)) // 1024))
