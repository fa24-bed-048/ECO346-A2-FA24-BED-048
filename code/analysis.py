# ECO346 Assignment 2 - FA24-BED-048
# Focus: Hungary. Others: Lao PDR, Iran, Panama, Tanzania, plus Pakistan.
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import squareform

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
wdi = pd.read_csv(BASE + "wdi_multi.csv")
countries = pd.read_csv(BASE + "countries.csv")
mpd = pd.read_csv(BASE + "mpd2023.csv")

FOCUS = "HUN"
SIX = ["HUN", "LAO", "IRN", "PAN", "TZA", "PAK"]
NAME = dict(zip(SIX, ["Hungary", "Lao PDR", "Iran", "Panama", "Tanzania", "Pakistan"]))
COL = dict(zip(SIX, ["#D55E00", "#0072B2", "#009E73", "#CC79A7", "#E69F00", "#000000"]))
os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"font.size": 10, "svg.fonttype": "none",
                     "axes.spines.top": False, "axes.spines.right": False})

def save(fig, name):
    fig.savefig(f"figures/{name}.svg", bbox_inches="tight")
    fig.savefig(f"figures/{name}.png", bbox_inches="tight", dpi=130)
    plt.close(fig)

def spread(values, gap):
    """Move label positions apart so they do not overlap."""
    out, last = {}, -np.inf
    for k, v in sorted(values.items(), key=lambda kv: kv[1]):
        last = max(v, last + gap)
        out[k] = last
    return out

# ---------- Cross-section (Q1-Q2) ----------
IND = ["gdppc_ppp", "life_exp", "u5mr", "ter_gross", "internet",
       "lfp_female", "fertility", "urban"]
window = wdi[wdi.year.between(2019, 2024)].sort_values("year")
xs = window.groupby("iso3")[IND].last().dropna()   # last() = latest non-missing value
print("Cross-section countries:", len(xs))
assert len(xs) == 137

# ---------- Question 1 ----------
def goal(x, lo, hi):
    return ((x - lo) / (hi - lo)).clip(0, 1)

s = pd.DataFrame(index=xs.index)
s["GDP per capita"] = goal(np.log(xs.gdppc_ppp), np.log(100), np.log(75000))
s["Life expectancy"] = goal(xs.life_exp, 20, 85)
s["Under-5 survival"] = goal(xs.u5mr, 200, 0)   # reversed: lower mortality is better
s["Tertiary enrollment"] = goal(xs.ter_gross, 0, 100)
s["Internet use"] = goal(xs.internet, 0, 100)
s["Women's participation"] = goal(xs.lfp_female, 0, 100)

five = s.iloc[:, :5]
idx = pd.DataFrame({"I1": five.mean(axis=1),
                    "I2": five.prod(axis=1) ** (1 / 5),
                    "I3": s.mean(axis=1)})
ranks = idx.rank(ascending=False, method="min").astype(int)
r6 = ranks.loc[SIX]
print("\nWorld ranks\n", r6)
print("Mean absolute rank change I1->I2: six =", (r6.I2 - r6.I1).abs().mean().round(2),
      " all =", (ranks.I2 - ranks.I1).abs().mean().round(2))
print("Mean absolute rank change I1->I3: six =", (r6.I3 - r6.I1).abs().mean().round(2),
      " all =", (ranks.I3 - ranks.I1).abs().mean().round(2))
print("\nGoalpost scores\n", s.loc[SIX].round(2).T)

fig, ax = plt.subplots(figsize=(8, 7))
left = spread({c: r6.loc[c, "I1"] for c in SIX}, 4.5)
right = spread({c: r6.loc[c, "I3"] for c in SIX}, 4.5)
for c in SIX:
    y = r6.loc[c].values
    ax.plot([0, 1, 2], y, "-o", color=COL[c], lw=3 if c == FOCUS else 1.8)
    for x in range(3):
        ax.annotate(str(y[x]), (x, y[x]), textcoords="offset points", xytext=(0, 6),
                    ha="center", fontsize=8, color=COL[c])
    ax.text(-0.1, left[c], NAME[c], ha="right", va="center", color=COL[c])
    ax.text(2.1, right[c], NAME[c], ha="left", va="center", color=COL[c])
ax.set_xticks([0, 1, 2], ["I1: arithmetic\n5 indicators", "I2: geometric\n5 indicators",
                          "I3: arithmetic\n6 indicators"])
ax.set_xlim(-0.55, 2.55)
ax.invert_yaxis()
ax.set_ylabel("World rank out of 137 (1 = highest)")
ax.set_title("Figure 1. World ranks under three composite indices")
save(fig, "figure1_slopegraph")

# ---------- Question 2 ----------
c2 = xs.copy()
c2["gdppc_ppp"] = np.log(c2.gdppc_ppp)
corr = c2.corr(method="spearman")
dist = 1 - corr.values
np.fill_diagonal(dist, 0)
order = leaves_list(linkage(squareform((dist + dist.T) / 2, checks=False),
                            method="average", optimal_ordering=True))
co = corr.iloc[order, order]
avg_abs = (corr.abs().sum() - 1) / (len(IND) - 1)
print("\nSpearman correlations\n", co.round(2).to_string())
print("\nMean |correlation| with the other seven\n", avg_abs.sort_values().round(3))

LAB = {"gdppc_ppp": "log GDP per capita", "life_exp": "Life expectancy",
       "u5mr": "Under-5 mortality", "ter_gross": "Tertiary enrollment",
       "internet": "Internet use", "lfp_female": "Women's participation",
       "fertility": "Fertility", "urban": "Urban share"}
fig, ax = plt.subplots(figsize=(8, 6.5))
im = ax.imshow(co, cmap="RdBu_r", vmin=-1, vmax=1)
names = [LAB[c] for c in co.columns]
ax.set_xticks(range(8), names, rotation=45, ha="right")
ax.set_yticks(range(8), names)
for i in range(8):
    for j in range(8):
        v = co.iat[i, j]
        ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=8,
                color="white" if abs(v) > 0.6 else "black")
fig.colorbar(im, ax=ax, label="Spearman rank correlation", shrink=0.8)
ax.set_title("Figure 2a. How the eight indicators move together (137 countries)")
save(fig, "figure2a_heatmap")

fig, axes = plt.subplots(2, 3, figsize=(11, 6.5), sharex=True, sharey=True)
med = s.median()
y = np.arange(6)
for ax, c in zip(axes.flat, SIX):
    ax.barh(y, s.loc[c], color=COL[c])
    ax.plot(med.values, y, "|", color="red", ms=16, mew=2)
    ax.set_title(NAME[c])
    ax.set_xlim(0, 1)
    ax.set_yticks(y, s.columns)
axes[0, 0].invert_yaxis()
fig.suptitle("Figure 2b. Goalpost scores (0-1); red tick = median of 137 countries")
fig.tight_layout()
save(fig, "figure2b_profiles")

# ---------- Question 3 ----------
def hp_trend(y, lam=100):
    n = len(y)
    D = np.diff(np.eye(n), 2, axis=0)
    return np.linalg.solve(np.eye(n) + lam * D.T @ D, y)

BASE_YEAR = 1989   # last year before the transition from central planning
h = mpd[(mpd.countrycode == FOCUS) & mpd.year.between(1950, 2022)].set_index("year").gdppc
logh = np.log(h)
ma = logh.rolling(5, center=True).mean()   # undefined for 2021 and 2022
hp = pd.Series(hp_trend(logh.values), index=logh.index)
growth = 100 * (logh[2022] - logh[1950]) / 72
print(f"\nBase year {BASE_YEAR}; average annual growth 1950-2022 = {growth:.2f}%")
print(pd.DataFrame({"gdppc": h, "log": logh, "MA5": ma, "HP": hp}).loc[2015:].round(3))
print(h.loc[[1950, 1978, 1989, 1993, 2008, 2009, 2022]])

fig, axes = plt.subplots(2, 2, figsize=(11, 7.5))
a, b, c_, d = axes.flat
a.plot(h.index, h, color=COL[FOCUS])
a.set_title("(a) Level, linear axis")
a.set_ylabel("GDP per capita (2011 int$)")
b.plot(h.index, h, color=COL[FOCUS])
b.set_yscale("log")
ticks = [3000, 5000, 10000, 20000, 30000]
b.set_yticks(ticks, [f"{t:,}" for t in ticks])
b.minorticks_off()
b.set_title("(b) Level, log axis")
b.set_ylabel("GDP per capita (2011 int$, log scale)")
index = 100 * h / h[BASE_YEAR]
c_.plot(index.index, index, color=COL[FOCUS])
c_.axhline(100, color="grey", lw=0.8, ls="--")
c_.axvline(BASE_YEAR, color="grey", lw=0.8, ls="--")
c_.set_title(f"(c) Index, {BASE_YEAR} = 100")
c_.set_ylabel("Index")
d.plot(logh.index, logh, color="grey", lw=1, label="log GDP per capita")
d.plot(ma.index, ma, color="#0072B2", lw=1.6, label="Centered 5-year moving average")
d.plot(hp.index, hp, color="#D55E00", lw=1.6, ls="--", label="HP trend (lambda = 100)")
d.set_title("(d) Trend and cycle")
d.set_ylabel("log GDP per capita")
d.legend(frameon=False, fontsize=8)
fig.suptitle("Figure 3. Hungary, GDP per capita, 1950-2022 (Maddison Project 2023)")
fig.tight_layout()
save(fig, "figure3_hungary")

# ---------- Question 4 ----------
p = mpd[mpd.year.between(1950, 2022)].pivot(index="year", columns="countrycode", values="gdppc")
p = p.dropna(axis=1).drop(columns=["RUS", "SUN", "CSK", "YUG"], errors="ignore")
print("\nPanel countries:", p.shape[1], " years:", p.shape[0])
assert p.shape == (73, 141)

fig, ax = plt.subplots(figsize=(10, 6.5))
ax.plot(p.index, p.values, color="lightgrey", lw=0.6)
for c in SIX:
    ax.plot(p.index, p[c], color=COL[c], lw=3 if c == FOCUS else 1.8)
ax.set_yscale("log")
ypos = spread({c: np.log10(p.loc[2022, c]) for c in SIX}, 0.075)
for c in SIX:
    ax.text(2023, 10 ** ypos[c], NAME[c], color=COL[c], va="center")
ax.set_xlim(1950, 2033)
ax.set_ylabel("GDP per capita (2011 int$, log scale)")
ax.set_title("Figure 4a. Six countries among 141 trajectories, 1950-2022")
save(fig, "figure4a_trajectories")

fig, ax = plt.subplots(figsize=(9, 6))
print("\nDoubling years")
for c in SIX:
    hit = p.index[p[c] >= 2 * p.loc[1950, c]]
    if len(hit) == 0:
        print(NAME[c], "never doubled")
        continue
    t0 = hit[0]
    part = p[c].loc[t0 - 10: t0 + 25]
    t = part.index - t0
    line = 100 * part / p.loc[t0, c]
    print(f"{NAME[c]}: {t0}  (t from {t.min()} to {t.max()}, index at end {line.iloc[-1]:.0f})")
    ax.plot(t, line, color=COL[c], lw=3 if c == FOCUS else 1.8, label=f"{NAME[c]} ({t0})")
ax.axvline(0, color="grey", ls="--", lw=0.8)
ax.axhline(100, color="grey", ls="--", lw=0.8)
ax.set_xlabel("Years from doubling year (t = 0)")
ax.set_ylabel("GDP per capita, index (t = 0 is 100)")
ax.set_title("Figure 4b. Before and after doubling 1950 income")
ax.legend(frameon=False, title="Country (doubling year)")
save(fig, "figure4b_eventtime")

sd6 = np.log(p[SIX]).std(axis=1)          # sample standard deviation (n - 1)
sdall = np.log(p).std(axis=1)
print("\nSD of log GDP pc, six:", sd6.loc[[1950, 1980, 2000, 2022]].round(2).to_dict())
print("SD of log GDP pc, all:", sdall.loc[[1950, 1980, 2000, 2022]].round(2).to_dict())
print("Population SD (n) of six:", np.log(p[SIX]).std(axis=1, ddof=0).loc[[1950, 2022]].round(2).to_dict())
print("Six: min", sd6.min().round(2), sd6.idxmin(), "max", sd6.max().round(2), sd6.idxmax())
print("Six countries in 1950 and 2022\n", p.loc[[1950, 2022], SIX].T)

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(sd6.index, sd6, color="#D55E00", lw=2, label="Six countries")
ax.plot(sdall.index, sdall, color="grey", lw=2, label="All 141 countries")
ax.set_ylim(0)
ax.set_ylabel("Standard deviation of log GDP per capita")
ax.set_title("Figure 4c. Sigma convergence, 1950-2022")
ax.legend(frameon=False)
save(fig, "figure4c_sigma")
