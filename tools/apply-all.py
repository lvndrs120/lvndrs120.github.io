#!/usr/bin/env python3
"""يطبّق كل تعديلات الموقع على المستودع (القيم الجديدة + حذف oms_vip وقسم AP). آمن لإعادة التشغيل."""
import os, re, sys, subprocess
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
VAL = dict(
    worker='https://weathered-rice-9b91.omsomer1.workers.dev',
    oauth='166264087849-c8gejdb4q5fdh49tjaarvgsigln040du.apps.googleusercontent.com',
    fb_app='1:80961964082:android:b6df1381e024a03e19542b', fb_project='lvndrs120-3bd3e', fb_sender='80961964082')
here = os.path.dirname(os.path.abspath(__file__))
# 1) المضيف + الـ Worker + OAuth + سجل MCP
subprocess.check_call([sys.executable, os.path.join(here, 'rebrand.py'), ROOT, '--worker', VAL['worker'], '--oauth', VAL['oauth'], '--apply'] + ([] if os.environ.get('INCLUDE_WORKFLOWS') else ['--skip-dir', '.github']))
def rw(path, fn):
    p = os.path.join(ROOT, path)
    if not os.path.exists(p): return
    s = open(p, encoding='utf-8').read(); n = fn(s)
    if n != s: open(p, 'w', encoding='utf-8').write(n)
# 2) حذف باقة oms_vip من الصفحات
def vip(s):
    s = s.replace(", 'oms_vip'", "")
    s = re.sub(r",\s*oms_vip: '⭐ OMS VIP',", ",", s)
    return re.sub(r"\n[ \t]*oms_vip:\s*\{ nameAr: 'OMS VIP',\s*badge: '⭐' \},?", "", s)
for f in ['admin.html', 'dashboard.html', 'market-admin.html', 'market-app.html', 'market-v2.html']: rw(f, vip)
# 3) حذف قسم حافز AP
def ap(s):
    s = re.sub(r"\n[ \t]*<div class=\"glass section\">\s*<h2>🏷️ حافز الـAP التراكمي \(رمزي\)</h2>\s*<div id=\"apEarningsList\">.*?</div>\s*</div>\n", "\n", s, flags=re.S)
    s = s.replace(" loadApEarnings();", "")
    i = s.find('async function loadApEarnings()')
    if i >= 0:
        m = re.search(r"\n(?:async function|function) ", s[i + 10:]); s = s[:i] + s[i + 10 + m.start() + 1:]
    return s
for f in ['admin.html', 'market-admin.html']: rw(f, ap)
# 4) قيم Firebase وحارس البناء
def fb(s):
    s = s.replace('"1:69681499733:android:e3dd242400fa10697e0edc"', '"%s"' % VAL['fb_app']).replace('"lavndr120-35bfd"', '"%s"' % VAL['fb_project']).replace('"69681499733"', '"%s"' % VAL['fb_sender'])
    s = s.replace("if any(('__FB_' + t + '__') in txt for t in ('APP_ID', 'PROJECT_ID', 'SENDER_ID')): raise SystemExit('Fill Firebase IDs in build-market-apk.yml first')\n              ", "")
    return s
if os.environ.get('INCLUDE_WORKFLOWS'): rw('.github/workflows/build-market-apk.yml', fb)
print('تم تطبيق كل التعديلات')
