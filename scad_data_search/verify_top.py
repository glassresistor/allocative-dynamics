"""
Fetch abstracts for shortlisted anchors to describe them accurately in docs/35.
Sources: EuropePMC (by DOI) + arXiv API (by id).
"""
import json, re, time, urllib.parse, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'scad-survey/1.0'})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode('utf-8', errors='ignore')

EPMC = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search'
ARXIV = 'http://export.arxiv.org/api/query'

DOIS = [
    ('10.1038/s41598-026-52140-3', 'eligibility-trace plasticity in Drosophila optic lobe connectome'),
    ('10.1371/journal.pbio.3003995', 'bridging energy and proteome allocation models'),
    ('10.1128/mbio.01519-19', 'single-cell metabolic dynamics during diauxic growth'),
    ('10.1371/journal.pcbi.1004399', 'galactose gene activation vs rate of environmental change'),
    ('10.1038/s41598-026-56200-6', 'semi-automated detection of cleaning interactions (ML)'),
    ('10.1007/s10071-025-02031-3', 'ManyFishes collaboration'),
]
ARXIDS = [
    ('2608.16033', 'R^3-Bench resource-rational reasoning under shared budgets'),
    ('2612.02941', 'Scaling Gain Estimator: dynamic test-time compute allocation'),
    ('2612.36720', 'spectral capacity directional constraints in continual learning'),
]

out = []
for doi, note in DOIS:
    try:
        q = f'DOI:"{doi}"'
        data = json.loads(get(f'{EPMC}?query={urllib.parse.quote(q)}&format=json&pageSize=1&resultType=core'))
        r = (data.get('resultList', {}).get('result') or [{}])[0]
        out.append({'kind': 'epmc', 'doi': doi, 'note': note,
                    'title': re.sub('<[^>]+>', '', r.get('title', '')),
                    'year': r.get('pubYear'), 'journal': (r.get('journalInfo') or {}).get('journal', {}).get('title', ''),
                    'abstract': re.sub(r'\s+', ' ', (r.get('abstractText') or '')[:1800])})
    except Exception as e:
        out.append({'kind': 'epmc', 'doi': doi, 'note': note, 'error': str(e)[:150]})
    time.sleep(2)

for aid, note in ARXIDS:
    try:
        xml = get(f'{ARXIV}?id_list={aid}')
        t = re.search(r'<title>(.*?)</title>', xml[xml.find('<entry>'):], flags=re.S)
        s = re.search(r'<summary>(.*?)</summary>', xml, flags=re.S)
        out.append({'kind': 'arxiv', 'id': aid, 'note': note,
                    'title': ' '.join(t.group(1).split()) if t else '',
                    'abstract': ' '.join(s.group(1).split())[:1200] if s else ''})
    except Exception as e:
        out.append({'kind': 'arxiv', 'id': aid, 'note': note, 'error': str(e)[:150]})
    time.sleep(3)

json.dump(out, open('top_verified.json', 'w'), indent=1)
for o in out:
    print('='*80)
    print(o.get('title') or o.get('id'), '|', o.get('year', ''), '|', o.get('journal', ''))
    print((o.get('abstract') or o.get('error', ''))[:700])
