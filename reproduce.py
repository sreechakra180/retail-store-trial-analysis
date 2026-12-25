"""Store trial check: compares each trial store with its most similar store, before and during the trial (Feb to Apr 2019)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("QVI_data.csv", parse_dates=["DATE"])
df["month"] = df.DATE.dt.to_period("M")
sales = df.pivot_table(index="month", columns="STORE_NBR", values="TOT_SALES", aggfunc="sum")
pre = sales.loc[:"2019-01"]
trial = sales.loc["2019-02":"2019-04"]
full = sales.columns[sales.notna().all()]

print(f"Transactions: {len(df):,}   stores: {df.STORE_NBR.nunique()}\n")
print("Trial  Control  Correlation  Sales change against control during the trial")
os.makedirs("outputs", exist_ok=True)
fig, ax = plt.subplots(1, 3, figsize=(13, 4.2))
for a, store in zip(ax, (77, 86, 88)):
    others = [s for s in full if s not in (77, 86, 88)]
    size = 1 - (pre[others].sum() - pre[store].sum()).abs() / pre[store].sum()
    corr = pre[others].corrwith(pre[store])
    control = (0.5 * corr + 0.5 * size).idxmax()
    scale = pre[store].sum() / pre[control].sum()
    uplift = trial[store].sum() / (trial[control].sum() * scale) - 1
    print(f"{store:>5}  {control:>7}  {corr[control]:>11.2f}  {uplift:+.1%}")
    x = sales.index.astype(str)
    a.plot(x, sales[store], label=f"Trial {store}", color="#c8702a")
    a.plot(x, sales[control] * scale, label=f"Control {control} (scaled)", color="#2a78a8")
    a.axvspan("2019-02", "2019-04", alpha=0.15, color="grey")
    a.set_title(f"Store {store}"); a.tick_params(axis="x", rotation=90, labelsize=7); a.legend(fontsize=7); a.set_ylim(0)
plt.tight_layout()
plt.savefig("outputs/trial.png", dpi=110)
