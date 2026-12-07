r"""Step 5: exploration checks on data\participants.csv, before any model.

Run from the project root with the virtual environment active:
    python scripts\24_explore_checks.py
Writes results\exploration_checks.txt (aggregate numbers only, safe to commit).
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

df = pd.read_csv(Path("data") / "participants.csv")
out = []


def log(text=""):
    print(text)
    out.append(str(text))


def flag(p, alpha=0.05):
    return "FLAG (p < 0.05)" if p < alpha else "ok (p >= 0.05)"


groups = [("NEUROCON", df[df.dataset == "NEUROCON"]),
          ("TaoWu", df[df.dataset == "TaoWu"]),
          ("ALL (pooled)", df)]

# ---------------------------------------------------------------- A
log("A. CLASS BALANCE AND MAJORITY-CLASS RATE (a model must beat this)")
for name, d in groups:
    n_pd, n_hc = int((d.label == 1).sum()), int((d.label == 0).sum())
    scans_pd = int(d.loc[d.label == 1, "n_bold"].sum())
    scans_hc = int(d.loc[d.label == 0, "n_bold"].sum())
    log(f"  {name}: subjects PD={n_pd}, HC={n_hc}, majority rate={max(n_pd, n_hc) / len(d):.3f} | "
        f"scans PD={scans_pd}, HC={scans_hc}, majority rate={max(scans_pd, scans_hc) / (scans_pd + scans_hc):.3f}")
log("  A dummy classifier has balanced accuracy 0.50 in every case.")
log()

# ---------------------------------------------------------------- B
log("B. AGE AND SEX AS CONFOUNDS (PD vs HC)")
for name, d in groups:
    pdg, hcg = d[d.label == 1], d[d.label == 0]
    u = stats.mannwhitneyu(pdg.age, hcg.age, alternative="two-sided")
    table = [[int((pdg.sex == "M").sum()), int((pdg.sex == "F").sum())],
             [int((hcg.sex == "M").sum()), int((hcg.sex == "F").sum())]]
    p_sex = stats.fisher_exact(table)[1]
    log(f"  {name}: age median PD={pdg.age.median():.1f}, HC={hcg.age.median():.1f}, "
        f"Mann-Whitney p={u.pvalue:.3f} -> {flag(u.pvalue)}")
    log(f"  {name}: sex [M,F] PD={table[0]}, HC={table[1]}, Fisher p={p_sex:.3f} -> {flag(p_sex)}")
log()

# ---------------------------------------------------------------- C
log("C. DATASET (= SCANNER, SITE) VERSUS DIAGNOSIS AND COVARIATES")
ct = pd.crosstab(df.dataset, df.group)
log("  Subjects per dataset and group:")
log("  " + ct.to_string().replace("\n", "\n  "))
p_share = stats.fisher_exact(ct.loc[["NEUROCON", "TaoWu"], ["PD", "HC"]].values)[1]
log(f"  PD share differs between datasets? Fisher p={p_share:.3f} -> {flag(p_share)}")
rule_acc = sum(ct.loc[ds].max() for ds in ct.index) / len(df)
log(f"  Accuracy of 'predict each dataset's majority class' = {rule_acc:.3f} "
    f"(pooled majority rate = {max((df.label == 1).mean(), (df.label == 0).mean()):.3f})")
for g in ["PD", "HC"]:
    a = df[(df.dataset == "NEUROCON") & (df.group == g)].age
    b = df[(df.dataset == "TaoWu") & (df.group == g)].age
    p = stats.mannwhitneyu(a, b, alternative="two-sided").pvalue
    log(f"  Age {g}: NEUROCON median={a.median():.1f}, TaoWu median={b.median():.1f}, p={p:.3f} -> {flag(p)}")
log("  From the sidecars and tables: TR 3.48 s vs 2 s, 137 vs 239 volumes, 1.5T vs 3T, "
    "so a pooled model could learn the dataset. Whether features predict the dataset is tested in Phases 4-5.")
log()

# ---------------------------------------------------------------- D
log("D. EVALUATION FEASIBILITY")
n_hc_all = int((df.label == 0).sum())
n_pd_all = int((df.label == 1).sum())
for k in (5, 10):
    log(f"  Stratified {k}-fold on all subjects: about {n_hc_all / k:.1f} HC and {n_pd_all / k:.1f} PD per test fold")
for train, test in (("NEUROCON", "TaoWu"), ("TaoWu", "NEUROCON")):
    tr, te = df[df.dataset == train], df[df.dataset == test]
    log(f"  Train {train} (PD={int((tr.label == 1).sum())}, HC={int((tr.label == 0).sum())}) -> "
        f"test {test} (PD={int((te.label == 1).sum())}, HC={int((te.label == 0).sum())}), "
        f"test majority rate={max((te.label == 1).mean(), (te.label == 0).mean()):.3f}")
multi = df[df.n_bold > 1]
log(f"  Subjects with more than one scan: {len(multi)} (all NEUROCON). Split by SUBJECT, never by scan.")
log()

# ---------------------------------------------------------------- E
log("E. CLINICAL STATE OF THE PD GROUP")
for name, d in groups[:2]:
    p = d[d.label == 1]
    log(f"  {name}: H&Y {p.hy.value_counts().sort_index().to_dict()}")
nc = df[(df.dataset == "NEUROCON") & (df.label == 1)]
log(f"  NEUROCON UPDRS motor ON mean={nc.updrs_motor_on.mean():.2f}, OFF mean={nc.updrs_motor_off.mean():.2f}")
tw = df[(df.dataset == "TaoWu") & (df.label == 1)]
log(f"  Tao Wu disease duration mean={tw.disease_duration.mean():.2f} years "
    f"(range {tw.disease_duration.min():g} to {tw.disease_duration.max():g})")
log("  No prodromal, drug-naive or longitudinal participants in either set.")
log()

# ---------------------------------------------------------------- F
log("F. NOT CHECKABLE YET (later phases)")
log("  Head motion (Phase 3), scanner predictability from features (Phases 4-5), "
    "medication at scan time (not stated for either set).")

Path("results").mkdir(exist_ok=True)
Path("results/exploration_checks.txt").write_text("\n".join(out), encoding="utf-8")
