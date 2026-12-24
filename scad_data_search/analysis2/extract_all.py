"""Extract quantitative claims from the three item-2/3 sources."""
import re, html

def clean(path):
    t = open(path, encoding='utf-8', errors='ignore').read()
    t = re.sub(r'<script.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<style.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t)
    return re.sub(r'\s+', ' ', t)


def show(text, keywords, width=900, maxhits=2):
    for kw in keywords:
        hits = list(re.finditer(re.escape(kw), text, flags=re.I))
        print(f'\n--- "{kw}": {len(hits)} hits')
        for m in hits[:maxhits]:
            s = max(0, m.start() - 250)
            print(text[s:m.end() + width])


print('=' * 30, 'CONNECTOME (Sci Rep 2026)')
t1 = clean('scad_data_search/analysis2/connectome.html') if False else None
import os
p = 'connectome.html'
txt = open(p, encoding='utf-8', errors='ignore').read()
print('size:', len(txt))
text = re.sub(r'<script.*?</script>', ' ', txt, flags=re.S)
text = re.sub(r'<style.*?</style>', ' ', text, flags=re.S)
text = re.sub(r'<[^>]+>', ' ', text)
text = html.unescape(text); text = re.sub(r'\s+', ' ', text)
show(text, ['symmetr', 'compression', 'description length', 'energy proxy',
            'mutual information', 'eligibility trace', '9-16', '%'])

print('\n' + '=' * 30, 'R3-BENCH (arXiv 2608.16033)')
txt = open('r3bench.html', encoding='utf-8', errors='ignore').read()
print('size:', len(txt))
text = re.sub(r'<script.*?</script>', ' ', txt, flags=re.S)
text = re.sub(r'<style.*?</style>', ' ', text, flags=re.S)
text = re.sub(r'<[^>]+>', ' ', text)
text = html.unescape(text); text = re.sub(r'\s+', ' ', text)
show(text, ['knapsack', 'oracle', 'budget', 'decomposition', 'gap', 'competence'])

print('\n' + '=' * 30, 'SPECTRAL CAPACITY (arXiv 2612.36720)')
txt = open('spectral.html', encoding='utf-8', errors='ignore').read()
print('size:', len(txt))
text = re.sub(r'<script.*?</script>', ' ', txt, flags=re.S)
text = re.sub(r'<style.*?</style>', ' ', text, flags=re.S)
text = re.sub(r'<[^>]+>', ' ', text)
text = html.unescape(text); text = re.sub(r'\s+', ' ', text)
show(text, ['spectrum', 'orthogonal', 'shared', 'condition number', 'interference'])
