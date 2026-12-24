import re, html

t = open('qmc.html', encoding='utf-8', errors='ignore').read()
text = re.sub(r'<[^>]+>', ' ', t)
text = html.unescape(text)
text = re.sub(r'\s+', ' ', text)

keywords = ['optimal product state', 'lower bound', 'K_4', 'tight example',
            'Monogamy of Entanglement on a Triangle', 'nonlinear triangle inequality']
for kw in keywords:
    hits = list(re.finditer(re.escape(kw), text))
    print(f'### {kw}: {len(hits)} hits')
    for m in hits[:2]:
        s = max(0, m.start() - 300)
        e = min(len(text), m.end() + 1500)
        print(f'--- @{m.start()} ---')
        print(text[s:e])
        print()
