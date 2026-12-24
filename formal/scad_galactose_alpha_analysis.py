"""
SCAD alpha-calibration on Nguyen-Huu et al. (PLoS Comput Biol 2015, doi:10.1371/journal.pcbi.1004399).

Re-analysis #1 from docs/35 §2.3 proposal 1: extract per-cell GAL-network induction times,
variability, and accumulation rates from the S1 Dataset (microfluidic glucose-depletion
assays at 10 depletion times), map conditions onto SCAD's alpha = tau_env / tau_loop,
and test against docs/20/docs/35 falsification criteria:

  F1'  sharp variability growth as alpha -> small (loop can't track environment);
       SCAD U3' two-walls predicts degradation on BOTH sides of an optimal window.
  F2'  Gal1p accumulates faster under slow depletion (paper's paradox) — does the
       Eval/Sample loop predict steeper accumulation at large alpha?
  F3'  fast-depletion cell cycles split into three temporally sequential groups with a
       highly variable intermediate group — criticality visible in single-cell dynamics.

Outputs: results/models/galactose_alpha.{json,png} + stdout verdict summary.
Data: scad_data_search/analysis1/S1_dataset.xlsx (S1 Dataset of the paper, downloaded).
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import openpyxl

XLSX = Path('../scad_data_search/analysis1/S1_dataset.xlsx')
# run from formal/ (cwd); outputs land in the repo-root results/models/ per corpus convention
OUT_JSON = Path('../results/models/galactose_alpha.json')
OUT_PNG = Path('../results/models/galactose_alpha.png')

# ---------------------------------------------------------------- parsing ----
def load_sheets():
    wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
    return {n.strip(): [list(r) for r in ws.iter_rows(values_only=True)]
            for n, ws in ((name, wb[name]) for name in wb.sheetnames)}


def parse_dep_time(sheet_name):
    m = re.match(r'^(\d+(?:\.\d+)?)h', sheet_name)
    return float(m.group(1)) if m else None


def find_row(rows, pred, start=0, stop=None):
    stop = len(rows) if stop is None else stop
    for i in range(start, stop):
        row = rows[i]
        vals = [v for v in row if v is not None and str(v).strip() != '']
        if vals and pred(vals[0] if isinstance(vals[0], str) else '', row):
            return i
    return None


def parse_yfp_block(rows):
    """Locate the Gal1p-YFP section: header row with 'Time (hr)', then per-run groups
    delimited by 'Red FI' columns. Returns list of runs, each = {'cells': {col_idx: series},
    'red_fi': [values], 'time': [values]}."""
    hdr = None
    for i, row in enumerate(rows):
        cells = [str(v).strip() if v is not None else '' for v in row]
        if 'Time (hr)' in cells:
            hdr = i
            break
    if hdr is None:
        return []
    header_cells = [str(v).strip() if v is not None else '' for v in rows[hdr]]
    red_cols = [j for j, c in enumerate(header_cells) if c.lower() == 'red fi']
    runs = []
    bounds = sorted(set(red_cols))
    for k, rc in enumerate(bounds):
        end = bounds[k + 1] if k + 1 < len(bounds) else max(len(r) for r in rows)
        times, red_fi, cell_series = [], [], {}
        for i in range(hdr + 1, len(rows)):
            row = list(rows[i]) + [None] * (end - len(row))
            t = row[0]
            if not isinstance(t, (int, float)):
                break
            times.append(float(t))
            red_fi.append(float(row[rc]) if isinstance(row[rc], (int, float)) else np.nan)
            for j in range(rc + 1, end):
                v = row[j]
                if isinstance(v, (int, float)):
                    cell_series.setdefault(j, []).append(float(v))
        runs.append({'time': times, 'red_fi': red_fi, 'cells': cell_series})
    return runs


def parse_budding_block(rows):
    """Locate the Budding-events section: header rows with run labels and numbered cells,
    then numeric data. Returns list of per-cell time lists (columns grouped by run)."""
    bhdr = None
    for i, row in enumerate(rows):
        vals = [str(v).strip() if v is not None else '' for v in row]
        if any('budding' in v.lower() for v in vals):
            bhdr = i
            break
    if bhdr is None:
        return []
    # numbered-cell row: within 4 rows below, the row with mostly small integers
    id_row = None
    for i in range(bhdr + 1, min(bhdr + 5, len(rows))):
        ints = [v for v in rows[i] if isinstance(v, (int, float)) and float(v).is_integer()]
        if len(ints) >= 3:
            id_row = i
            break
    if id_row is None:
        return []
    cell_cols = [j for j, v in enumerate(rows[id_row]) if isinstance(v, (int, float)) and float(v).is_integer()]
    series = {j: [] for j in cell_cols}
    i = id_row + 1
    while i < len(rows):
        row = rows[i]
        first = row[0] if row else None
        if isinstance(first, str) and ('fluorescent' in first.lower() or 'time (hr)' in first.lower()):
            break
        vals = [v for v in row if v is not None and str(v).strip() != '']
        if len(vals) == 0:
            i += 1
            continue
        allnum = all(isinstance(v, (int, float)) or v is None for v in row[:len(cell_cols) + 2])
        if not allnum and any(isinstance(v, str) for v in vals):
            break
        for j in cell_cols:
            v = row[j] if j < len(row) else None
            if isinstance(v, (int, float)):
                series[j].append(float(v))
        i += 1
    return [v for v in series.values() if len(v) >= 2]


# ------------------------------------------------------- induction analysis ----
def smooth(y, w=5):
    k = np.ones(w) / w
    return np.convolve(y, k, mode='same')


def induction_time(t, y, frac=0.5, sustain=6):
    """First sustained crossing of baseline + frac*(rise). Returns (t_ind or None, base, rise, slope)."""
    ys = smooth(np.asarray(y, dtype=float))
    n = len(ys)
    if n < 12:
        return None, np.nan, np.nan, np.nan
    pre = max(3, n // 5)
    base = float(np.median(ys[:pre]))
    rise = float(np.max(ys) - base)
    if rise <= 0.2 * abs(base):
        return None, base, rise, np.nan          # never activates
    thr = base + frac * rise
    above = ys >= thr
    idx = None
    for i in range(n - sustain):
        if all(above[i:i + sustain]):
            idx = i
            break
    if idx is None:
        return None, base, rise, np.nan
    t_ind = float(t[idx])
    # initial accumulation slope: linear fit on [t_ind, t_ind+2h] of smoothed trace
    m = (np.asarray(t) >= t_ind) & (np.asarray(t) <= t_ind + 2.0)
    if np.sum(m) >= 4:
        A = np.vstack([np.asarray(t)[m], np.ones(np.sum(m))]).T
        slope, intercept = np.linalg.lstsq(A, ys[m], rcond=None)[0]
    else:
        slope = np.nan
    return t_ind, base, rise, float(slope)


def glucose_zero_time(times, red_fi):
    """Time when the Red-FI environmental proxy falls below 25% of its early plateau."""
    if len(times) == 0 or all(np.isnan(v) for v in red_fi):
        return np.nan
    rf = np.asarray(red_fi, dtype=float)
    early = np.nanmedian(rf[:max(3, len(rf) // 10)])
    below = rf < 0.25 * early if not np.isnan(early) else np.zeros(len(rf), bool)
    idx = np.argmax(below) if below.any() else -1
    return float(times[idx]) if idx >= 0 else np.nan


def summarize_condition(dep_h, runs):
    stats = {'dep_time_hr': dep_h, 'n_runs': len(runs), 't_ind': [], 'slopes': [],
             'lags_vs_glucose_zero': [], 'nonresponder_frac': []}
    for run in runs:
        t = np.asarray(run['time'], dtype=float)
        gz = glucose_zero_time(t, run['red_fi'])
        n_cells = len(run['cells'])
        nr = 0
        for col, y in run['cells'].items():
            if len(y) < 12:
                continue
            t_ind, base, rise, slope = induction_time(t[:len(y)], np.asarray(y)[:len(t)])
            if t_ind is None:
                nr += 1
                continue
            stats['t_ind'].append(float(t_ind))
            if not np.isnan(slope):
                stats['slopes'].append(float(slope))
            if not np.isnan(gz):
                stats['lags_vs_glucose_zero'].append(float(t_ind - gz))
        stats['nonresponder_frac'] += [nr / max(n_cells, 1)]
    ti = np.asarray(stats['t_ind'])
    out = dict(stats)
    out.pop('slopes', None); out.pop('lags_vs_glucose_zero', None)  # keep full in JSON separately
    if len(ti):
        out['n_cells_induced'] = int(len(ti))
        out['median_t_ind_hr'] = float(np.median(ti))
        out['std_t_ind_hr'] = float(np.std(ti, ddof=1)) if len(ti) > 1 else np.nan
        out['cv_t_ind'] = out['std_t_ind_hr'] / max(out['median_t_ind_hr'], 1e-9)
    sl = [s for s in stats.get('slopes', []) if not np.isnan(s)]
    lg = [l for l in stats.get('lags_vs_glucose_zero', []) if not np.isnan(l)]
    out['median_rise_slope'] = float(np.median(sl)) if sl else np.nan
    out['median_lag_after_glucose_zero_hr'] = float(np.median(lg)) if lg else np.nan
    out['mean_nonresponder_frac'] = float(np.mean(stats['nonresponder_frac'])) if stats['nonresponder_frac'] else np.nan
    return out, {'t_ind': ti.tolist(), 'slopes': sl[:400], 'lags': lg[:400]}


def budding_stats(dep_h, series_list):
    cycles = []
    for s in series_list:
        s = np.sort(np.asarray(s))
        d = np.diff(s)
        cycles.extend(d.tolist())
    c = np.asarray(cycles)
    if len(c) < 3:
        return {'dep_time_hr': dep_h, 'n_cycles': int(len(c)), 'median_cycle_hr': None, 'cv_cycle': None}
    med = float(np.median(c))
    return {'dep_time_hr': dep_h, 'n_cycles': int(len(c)), 'median_cycle_hr': med,
            'std_cycle_hr': float(np.std(c, ddof=1)), 'cv_cycle': float(np.std(c, ddof=1) / max(med, 1e-9))}


def main():
    sheets = load_sheets()
    conditions = []   # (dep_h, summary, raw)
    budding_all = []
    for name, rows in sheets.items():
        dep = parse_dep_time(name)
        if dep is None or 'delay' in name.lower() or name == 'Description':
            continue
        runs = parse_yfp_block(rows)
        if not runs:
            print(f'  !! no YFP block parsed for {name}')
            continue
        summ, raw = summarize_condition(dep, runs)
        conditions.append((dep, summ, raw))
        bs = budding_stats(dep, parse_budding_block(rows))
        budding_all.append(bs)
        print(f'  {name:14s} dep={dep:5.2f}h runs={len(runs)} induced={summ.get("n_cells_induced",0):3d} '
              f'med_t_ind={summ.get("median_t_ind_hr", float("nan")):.2f} std={summ.get("std_t_ind_hr", float("nan")):.2f}')

    conditions.sort(key=lambda c: c[0])

    # tau_loop proxy: median lag after glucose-zero across the SLOWEST half of conditions
    slow = [c for c in conditions if c[1].get('median_lag_after_glucose_zero_hr') is not None]
    lags_sorted = sorted(slow, key=lambda c: -c[0])[:max(1, len(slow) // 2)]
    tau_loop = float(np.nanmedian([c[1]['median_lag_after_glucose_zero_hr'] for c in lags_sorted])) if lags_sorted else np.nan
    print(f'\ntau_loop proxy (median activation lag at slow depletion): {tau_loop:.3f} hr')

    alpha = [(dep, tau_loop and dep / tau_loop) for dep, _, _ in conditions]
    print('alpha = T_dep / tau_loop per condition:')
    for (dep, a), (_, summ, _) in zip(alpha, conditions):
        print(f'  T_dep={dep:5.2f}h  alpha={a if a is None else round(a,3)}')

    # ------------------------------------------------------------- plots ----
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))

    xs = [c[0] for c in conditions]
    sigmas = [c[1].get('std_t_ind_hr', np.nan) for c in conditions]
    meds = [c[1].get('median_t_ind_hr', np.nan) for c in conditions]
    cvs = [c[1].get('cv_t_ind', np.nan) for c in conditions]

    ax = axes[0]
    ax.plot(xs, sigmas, 'o-', label='std(t_ind)')
    ax2 = ax.twinx()
    ax2.plot(xs, meds, 's--', color='tab:red', alpha=0.7, label='median t_ind')
    ax.set_xlabel('glucose depletion time T_dep (hr)  [tau_env knob]')
    ax.set_ylabel('variability of induction time (hr)', color='C0')
    ax2.set_ylabel('median induction time (hr)', color='tab:red')
    ax.set_title('F1\': variability vs depletion rate\n(SCAD: wall structure near critical alpha)')
    fig.legend(loc='upper center', ncol=2, fontsize=8)

    slopes = [c[1].get('median_rise_slope', np.nan) for c in conditions]
    ax = axes[1]
    ax.plot(xs, slopes, '^-', color='tab:green')
    ax.set_xlabel('T_dep (hr)')
    ax.set_ylabel('Gal1p accumulation slope (FI/hr)')
    ax.set_title('F2\': accumulation speed vs depletion rate\n(paper paradox: slow -> faster?)')

    ax = axes[2]
    bxs = [b['dep_time_hr'] for b in budding_all if b.get('cv_cycle') is not None]
    bys = [b['cv_cycle'] for b in budding_all if b.get('cv_cycle') is not None]
    ax.plot(bxs, bys, 'o-', color='tab purple' if False else 'purple')
    ax.set_xlabel('T_dep (hr)')
    ax.set_ylabel('CV of inter-budding intervals')
    ax.set_title('F3\': cell-cycle variability vs depletion rate')

    fig.suptitle('SCAD alpha-calibration on Nguyen-Huu et al. 2015 (S1 Dataset re-analysis)', fontsize=11)
    fig.tight_layout()
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PNG, dpi=140)

    # ------------------------------------------------------------- verdict ----
    verifiable = [(dep, s.get('std_t_ind_hr'), s.get('cv_t_ind')) for dep, _, s in conditions]
    finite = [v for v in verifiable if v[1] is not None and np.isfinite(v[1])]
    verdict = {'tau_loop_proxy_hr': tau_loop,
               'alpha_per_condition': [{'T_dep_hr': d, 'alpha': (d / tau_loop) if tau_loop else None} for d, _, _ in conditions],
               'sigma_vs_Tdep': verifiable,
               'notes': ['F1\' tested via variability profile; two-walls prediction = degradation at both ends',
                         'F2\' sign of slope vs T_dep relation', 'F3\' CV cycle profile']}
    OUT_JSON.write_text(json.dumps({'conditions': [{'summary': s, 'raw_n_t_ind': len(r['t_ind'])} for _, s, r in conditions],
                                    'budding': budding_all,
                                    'verdict_inputs': verdict}, indent=1))
    print(f'\nwrote {OUT_JSON} and {OUT_PNG}')


if __name__ == '__main__':
    main()
