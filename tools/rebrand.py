#!/usr/bin/env python3
"""يستبدل القيم القديمة في نسخة المستودع بالجديدة.
معاينة:  python3 tools/rebrand.py /path/to/repo --worker https://NEW.workers.dev --oauth 123-abc.apps.googleusercontent.com --fb-app 1:123:android:abc --fb-project my-proj --fb-sender 123
تنفيذ:   أضف --apply
(المضيف lavndrs120.github.io ← lvndrs120.github.io يُستبدل دائماً؛ --worker و--oauth اختياريان لكن مطلوبان للعمل الفعلي)"""
import os, re, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument('repo'); ap.add_argument('--worker'); ap.add_argument('--oauth'); ap.add_argument('--fb-app'); ap.add_argument('--fb-project'); ap.add_argument('--fb-sender'); ap.add_argument('--apply', action='store_true'); ap.add_argument('--skip-dir', action='append', default=[])
a = ap.parse_args()
rules = [(re.compile(r'io\.github\.lavndrs120/'), 'io.github.lvndrs120/', 'اسم سجل MCP'), (re.compile(r'lavndrs120/lavndrs120\.github\.io'), 'lvndrs120/lvndrs120.github.io', 'اسم المستودع'), (re.compile(r'lavndrs120\.github\.io'), 'lvndrs120.github.io', 'مضيف Pages')]
if a.worker: rules.append((re.compile(r'https://[a-z0-9-]+\.[a-z0-9-]+\.workers\.dev'), a.worker.rstrip('/'), 'رابط الـ Worker'))
if a.oauth: rules.append((re.compile(r'\d{9,}-[a-z0-9]+\.apps\.googleusercontent\.com'), a.oauth, 'معرّف OAuth'))
for tok, val, nm in (('__FB_APP_ID__', a.fb_app, 'Firebase App ID'), ('__FB_PROJECT_ID__', a.fb_project, 'Firebase Project ID'), ('__FB_SENDER_ID__', a.fb_sender, 'Firebase Sender ID')):
    if val: rules.append((re.compile(re.escape(tok)), val, nm))
EXT = ('.html', '.js', '.yml', '.yaml', '.json', '.md', '.txt', '.xml', '.py', '.gradle', '.java', '.toml', '.webmanifest')
tot = {}; files = 0
for root, dirs, fs in os.walk(a.repo):
    dirs[:] = [d for d in dirs if d != '.git' and d not in a.skip_dir]
    for f in fs:
        if not f.lower().endswith(EXT): continue
        p = os.path.join(root, f)
        try: s = open(p, encoding='utf-8').read()
        except Exception: continue
        n = s
        for rx, to, name in rules:
            n, c = rx.subn(to, n)
            if c: tot[name] = tot.get(name, 0) + c
        if n != s:
            files += 1
            if a.apply: open(p, 'w', encoding='utf-8').write(n)
print(('تم التنفيذ' if a.apply else 'معاينة فقط'), '—', files, 'ملف')
for k, v in tot.items(): print(' ', k, v)
