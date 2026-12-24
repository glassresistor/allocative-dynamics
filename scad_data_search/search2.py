"""
Pass 2: field-restricted EuropePMC queries (TITLE/ABSTRACT) + extra arXiv probes.
Same SCAD-construct mapping as pass 1; output digest2.txt / digest2.json.
"""
import json, re, time, urllib.parse, urllib.request

def get_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'scad-survey/1.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8', errors='ignore'))

EPMC = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search'
ARXIV = 'http://export.arxiv.org/api/query'

def epmc(q, n=12):
    url = f'{EPMC}?query={urllib.parse.quote(q)}&format=json&pageSize={n}&sort=P_PDATE_D%20desc'
    data = get_json(url)
    out = []
    for r in data.get('resultList', {}).get('result', []):
        ji = r.get('journalInfo') or {}
        jr = (ji.get('journal') or {}) if isinstance(ji, dict) else {}
        out.append({'title': re.sub('<[^>]+>', '', r.get('title', '')),
                    'year': r.get('pubYear') or '?', 'src': jr.get('medAbbrev', ''),
                    'doi': r.get('doi', ''), 'pmid': r.get('pmid', '')})
    return out

def arxiv(q, n=10):
    url = f'{ARXIV}?search_query={urllib.parse.quote(q)}&start=0&max_results={n}&sortBy=submittedDate&sortOrder=descending'
    req = urllib.request.Request(url, headers={'User-Agent': 'scad-survey/1.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        xml = r.read().decode('utf-8', errors='ignore')
    out = []
    for e in re.findall(r'<entry>(.*?)</entry>', xml, flags=re.S):
        t = re.search(r'<title>(.*?)</title>', e, flags=re.S)
        d = re.search(r'<published>(\d{4})', e)
        aid = re.search(r'<id>http://arxiv.org/abs/(.*?)</id>', e)
        out.append({'title': ' '.join(t.group(1).split()) if t else '', 'year': d.group(1) if d else '?',
                    'src': 'arXiv', 'doi': '', 'pmid': aid.group(1) if aid else ''})
    return out

QUERIES = [
    # insect memory / energetics — field-restricted
    ('bee_energy_ds', 'F_complete: measured energetic cost of learning/foraging in bees & ants', 'epmc',
     '(TITLE:(honeybee OR bee OR ant) AND (ABSTRACT:"energetic" OR ABSTRACT:"energy budget" OR ABSTRACT:"metabolic cost") AND (ABSTRACT:learning OR ABSTRACT:navigation OR ABSTRACT:foraging))'),
    ('insect_cog_energetics', 'F_complete tradeoff theory applied to invertebrates', 'epmc',
     '(TITLE:"cognitive energetics" OR TITLE:"metabolic cost of learning" OR (ABSTRACT:"cognitive energetics" AND ABSTRACT:animal))'),
    ('bee_reversal', 'N3/N6: reversal & extinction learning curves in bees/flies (decay structure)', 'epmc',
     '(TITLE:(honeybee OR Drosophila OR fly) AND (TITLE:reversal OR TITLE:extinction OR TITLE:"learning set"))'),
    ('engram_dataset', 'W3/N6 substrate: engram/mushroom-body data with public availability', 'epmc',
     '(ABSTRACT:"mushroom body" AND ABSTRACT:(memory OR engram) AND (ABSTRACT:dataset OR ABSTRACT:transcriptom* OR ABSTRACT:"connectome"))'),
    ('flywire_connectome', 'N2/P2 nesting: full connectome resources usable as coupling structure', 'epmc',
     '(TITLE:FlyWire OR TITLE:connectome) AND (TITLE:Drosophila OR TITLE:insect)'),
    # marine
    ('manyfishes', 'marine cognition landscape anchor + data collaboration', 'epmc',
     '(TITLE:ManyFishes OR (ABSTRACT:"comparative cognition" AND ABSTRACT:fish))'),
    ('cephalo_learn', 'alpha regimes in molluscs: cephalopod learning experiments', 'epmc',
     '(TITLE:(octopus OR cephalopod OR cuttlefish OR squid) AND (TITLE:learning OR TITLE:memory OR TITLE:cognition))'),
    ('cleaner_fish_cog', 'marine social cognition with published behavioral data', 'epmc',
     "(ABSTRACT:\"cleaner fish\" OR ABSTRACT:\"cleaner wrasse\") AND (ABSTRACT:recognition OR ABSTRACT:learning OR ABSTRACT:cognition)"),
    # cellular resource allocation
    ('proteome_growth_law', 'core SCAD object at cell scale: proteome allocation / growth laws', 'epmc',
     '(TITLE:"proteome allocation" OR TITLE:"growth law" OR (ABSTRACT:"resource allocation" AND ABSTRACT:bacteria))'),
    ('single_cell_diauxic', 'alpha/tau_env single-cell: metabolic state transitions with time-resolved data', 'epmc',
     '(ABSTRACT:(diauxic OR "carbon source shift" OR "metabolic transition") AND (ABSTRACT:"single cell" OR ABSTRACT:single-cell) AND (ABSTRACT:transcriptom* OR ABSTRACT:"time-lapse" OR ABSTRACT:dynamics))'),
    ('mt_cognition', 'W3 substrate link: microtubules and cognition/memory experiments', 'epmc',
     '(TITLE:microtubule* AND (TITLE:memory OR TITLE:cognition OR TITLE:learning OR TITLE:"neural"))'),
    # ML side, extra probes
    ('test_time_compute', 'F_complete argmax at inference: test-time compute allocation benchmarks', 'arxiv',
     'all:"test-time compute" AND all:(allocation OR budget)'),
    ('green_ai_energy', 'cost/energy accounting in continual & lifelong learning (N6 interference analogs)', 'arxiv',
     'all:"continual learning" AND all:energy'),
    ('meta_rl_resource', 'resource-rational meta-RL / compute-constrained agents', 'arxiv',
     '(all:"meta-reinforcement" OR all:"compute budget") AND all:(allocation OR rational)'),
]

out = []
for tag, construct, src, q in QUERIES:
    rec = {'tag': tag, 'construct': construct, 'source': src, 'query': q, 'results': []}
    try:
        rec['results'] = epmc(q) if src == 'epmc' else arxiv(q)
    except Exception as ex:
        rec['error'] = str(ex)[:200]
    out.append(rec)
    time.sleep(2.5)

json.dump(out, open('digest2.json', 'w'), indent=1)
lines = []
for rec in out:
    lines.append(f"\n##### {rec['tag']}  [{rec['source']}]  construct: {rec['construct']}")
    if 'error' in rec:
        lines.append(f"  ERROR: {rec['error']}")
    for r in rec['results'][:12]:
        lines.append(f"  ({r['year']}) {r['title'][:160]}  [{r.get('doi') or r.get('pmid')}]")
open('digest2.txt', 'w').write('\n'.join(lines))
print(f'{len(out)} queries; total hits: {sum(len(r["results"]) for r in out)}')
