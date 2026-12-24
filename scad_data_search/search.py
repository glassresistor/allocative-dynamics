"""
Deep-search sweep for existing data/experiments analyzable from the SCAD perspective.
Sources: EuropePMC (bio/biomed, recent-first) + arXiv API (ML side).
Each query maps to a SCAD construct: alpha = tau_env/tau_loop regimes, kappa walls,
N3/N6 eligibility-trace dynamics, N4/U3 nesting & scale invariance, F_complete tradeoffs.
Output: digest.txt with compact per-query results; raw JSON kept for provenance.
"""
import json
import time
import urllib.parse
import urllib.request

def get_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'scad-survey/1.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8', errors='ignore'))

EPMC = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search'
ARXIV = 'http://export.arxiv.org/api/query'

# (tag, SCAD construct targeted, source, query)
QUERIES = [
    # --- insect memory & cognitive energetics ---
    ('insect_mem_energy', 'F_complete tradeoffs: measured energy cost of learning/navigation in insects', 'epmc',
     '(honeybee OR Drosophila OR "desert ant" OR Cataglyphis) AND (memory OR learning OR navigation) AND (energy OR metabolic OR caloric)'),
    ('cog_energetics', 'F_complete tradeoffs: cognitive energetics program broadly', 'epmc',
     '"cognitive energetics" OR "metabolic cost of cognition"'),
    ('bee_reversal_ds', 'N3/N6 traces: reversal/extinction learning datasets in bees (decay & interference structure)', 'epmc',
     '(honeybee OR Apis) AND (reversal OR extinction OR "learning set") AND (memory OR learning)'),
    ('fly_mb_trace', 'N3/N6/W3 substrate: mushroom-body memory trace data with public availability', 'epmc',
     '(Drosophila OR fly) AND ("mushroom body" OR olfactory) AND (memory trace OR engram) AND (dataset OR transcriptom* OR imaging)'),
    ('fly_behavior_ds', 'alpha regimes: open behavioral time-series in insects', 'epmc',
     '(Drosophila OR honeybee) AND (behavioral tracking OR "time series") AND (open data OR dataset OR public)'),
    # --- marine life memory/cognition ---
    ('ceph_cog', 'alpha/N4 nesting: cephalopod learning & cognition experiments', 'epmc',
     '(octopus OR cephalopod OR cuttlefish) AND (learning OR memory OR cognition OR behavioral flexibility)'),
    ('zebrafish_social', 'N2/P2 nesting analogs: social transmission datasets with open availability', 'epmc',
     '(zebrafish OR "cleaner wrasse" OR coral reef fish) AND (social learning OR "social transmission" OR foraging) AND (dataset OR database OR public)'),
    ('marine_cog_review', 'survey-level anchor for marine cognition data landscape', 'epmc',
     '"marine cognition" OR "fish cognition" AND review'),
    # --- cellular biology / resource allocation ---
    ('proteome_alloc', 'core SCAD object: proteome/metabolic allocation tradeoffs (growth-law style argmax)', 'epmc',
     '("proteome allocation" OR "resource allocation") AND (bacteria OR yeast) AND (growth law OR tradeoff OR fitness)'),
    ('single_cell_metab', 'alpha/tau_env at cellular level: single-cell metabolic state transitions', 'epmc',
     '("single cell" OR single-cell) AND (metabolic state OR "carbon source shift" OR diauxic) AND (dataset OR time-lapse OR transcriptom*)'),
    ('mt_memory', 'W3 substrate link: microtubule disruption and memory/learning experiments', 'epmc',
     '(microtubule* OR tubulin) AND (memory OR learning OR cognition) AND (impairment OR disruption OR inhibitor OR taxol)'),
    # --- machine learning side (arXiv, recent-first) ---
    ('res_rational_ml', 'F_complete argmax under bounded resources: resource-rational / compute-allocation ML', 'arxiv',
     'all:"resource rational" OR all:"compute allocation" AND all:reinforcement'),
    ('continual_interf', 'N6 interference bounds analogs in continual learning benchmarks', 'arxiv',
     'all:"continual learning" AND all:"interference" AND all:benchmark'),
    ('world_model_selfmodel', 'Theorem I self-model fixed points: world/self models in agents', 'arxiv',
     'all:"self-model" OR (all:"world model" AND all:agent)'),
]

out = []
for tag, construct, src, q in QUERIES:
    rec = {'tag': tag, 'construct': construct, 'source': src, 'query': q, 'results': []}
    try:
        if src == 'epmc':
            url = f'{EPMC}?query={urllib.parse.quote(q)}&format=json&pageSize=15&sort=P_PDATE_D%20desc'
            data = get_json(url)
            for r in data.get('resultList', {}).get('result', []):
                rec['results'].append({
                    'title': r.get('title', ''),
                    'year': (r.get('pubYear') or '?'),
                    'src': r.get('journalInfo', {}).get('journal', {}).get('medAbbrev', '') if isinstance(r.get('journalInfo'), dict) else '',
                    'doi': r.get('doi', ''),
                    'pmid': r.get('pmid', ''),
                })
        else:
            url = f'{ARXIV}?search_query={urllib.parse.quote(q)}&start=0&max_results=12&sortBy=submittedDate&sortOrder=descending'
            req = urllib.request.Request(url, headers={'User-Agent': 'scad-survey/1.0'})
            with urllib.request.urlopen(req, timeout=30) as r:
                xml = r.read().decode('utf-8', errors='ignore')
            import re
            entries = re.findall(r'<entry>(.*?)</entry>', xml, flags=re.S)
            for e in entries:
                t = re.search(r'<title>(.*?)</title>', e, flags=re.S)
                d = re.search(r'<published>(\d{4})', e)
                aid = re.search(r'<id>http://arxiv.org/abs/(.*?)</id>', e)
                rec['results'].append({'title': ' '.join(t.group(1).split()) if t else '',
                                       'year': d.group(1) if d else '?',
                                       'src': 'arXiv', 'doi': '', 'pmid': aid.group(1) if aid else ''})
    except Exception as ex:
        rec['error'] = str(ex)[:200]
    out.append(rec)
    time.sleep(2.5)

with open('digest.json', 'w') as f:
    json.dump(out, f, indent=1)

lines = []
for rec in out:
    lines.append(f"\n##### {rec['tag']}  [{rec['source']}]  construct: {rec['construct']}")
    if 'error' in rec:
        lines.append(f"  ERROR: {rec['error']}")
    for r in rec['results'][:12]:
        lines.append(f"  ({r['year']}) {r['title'][:150]}  [{r.get('doi') or r.get('pmid')}]")
open('digest.txt', 'w').write('\n'.join(lines))
print(f'{len(out)} queries; digest written. Total hits: {sum(len(r["results"]) for r in out)}')
