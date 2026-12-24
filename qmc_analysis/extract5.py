import re, html

t = open('qmc.html', encoding='utf-8', errors='ignore').read()
text = re.sub(r'<[^>]+>', ' ', t)
text = html.unescape(text)
text = re.sub(r'\s+', ' ', text)

for kw in ['unconditionally optimal', 'is tight', 'cannot do better', 'gap of 1/2 between',
           'Example 1', 'Fact 3', 'Theorem 4']:
    hits = list(re.finditer(re.escape(kw), text))
    print(f'### {kw}: {len(hits)}')
    for m in hits[:2]:
        s = max(0, m.start() - 600)
        e = min(len(text), m.end() + 1200)
        print(f'--- @{m.start()} ---')
        print(text[s:e])
        print()
