"""
Project: Advanced Math - Topic: Consumer spending across EU countries
Question: Do spending patterns of young and old households in Belgium
differ from those in other EU countries?

Data: Eurostat hbs_str_t225 (Household Budget Survey), for the year 2020.
Values are in "per mille": out of every 1000 euro a household spends,
how much goes to each category.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)

# 1. Load and filter the data ----------
df = pd.read_csv("data/hbs_str_t225__custom_24566720_linear.csv")

# The 12 main spending categories (COICOP level 1) with short labels
categories = {
    "Food and non-alcoholic beverages": "Food",
    "Alcoholic beverages, tobacco and narcotics": "Alcohol & tobacco",
    "Clothing and footwear": "Clothing",
    "Housing, water, electricity, gas and other fuels": "Housing & energy",
    "Furnishings, household equipment and routine household maintenance": "Furnishings",
    "Health": "Health",
    "Transport": "Transport",
    "Communications": "Communications",
    "Recreation and culture": "Recreation",
    "Education": "Education",
    "Restaurants and hotels": "Restaurants & hotels",
    "Miscellaneous goods and services": "Other",
}

YOUNG = "Less than 30 years"
OLD = "60 years or over"

# EU member states only (no EU totals, no non-EU countries)
eu_countries = [
    "Austria", "Belgium", "Bulgaria", "Croatia", "Cyprus", "Czechia", "Denmark",
    "Estonia", "Finland", "France", "Germany", "Greece", "Hungary", "Ireland",
    "Italy", "Latvia", "Lithuania", "Luxembourg", "Malta", "Netherlands",
    "Poland", "Portugal", "Romania", "Slovakia", "Slovenia", "Spain", "Sweden",
]

data = df[
    (df["TIME_PERIOD"] == 2020)
    & (df["coicop"].isin(categories))
    & (df["age"].isin([YOUNG, OLD]))
    & (df["geo"].isin(eu_countries))
].dropna(subset=["OBS_VALUE"])
data = data.assign(category=data["coicop"].map(categories))

# Table: one row per (country, category), one column per age group
table = data.pivot_table(index=["geo", "category"], columns="age", values="OBS_VALUE")
table = table.dropna()
table["gap"] = table[OLD] - table[YOUNG]  # positive = older households spend more

# 2. Analysis, part 1: young and old households in Belgium ----------
be = table.loc["Belgium"].reindex(categories.values())
print("ANALYSIS 1 - Belgium 2020, per mille of total spending")
print(be.round(1).to_string())
print()

fig, ax = plt.subplots(figsize=(9, 6))
y = range(len(be))
ax.barh([i + 0.2 for i in y], be[YOUNG], height=0.4, label="Under 30", color="#4C72B0")
ax.barh([i - 0.2 for i in y], be[OLD], height=0.4, label="60 and over", color="#DD8452")
ax.set_yticks(list(y))
ax.set_yticklabels(be.index)
ax.invert_yaxis()
ax.set_xlabel("Share of total spending (per mille)")
ax.set_title("Belgium 2020: what young and old households spend on")
ax.legend()
plt.tight_layout()
plt.savefig("figures/fig1_belgium_young_vs_old.pdf")
plt.savefig("figures/fig1_belgium_young_vs_old.png", dpi=150)
plt.close()

# 3. Analysis, part 2: is Belgium's age gap unusual compared to other EU countries? ----------
# For every category: mean and standard deviation of the gap over all EU countries,
# then the z-score of Belgium = (Belgium gap - mean) / standard deviation
gaps = table["gap"].unstack("category")  # rows = countries, columns = categories
summary = pd.DataFrame({
    "Belgium gap": gaps.loc["Belgium"],
    "EU mean gap": gaps.mean(),
    "EU std": gaps.std(),
    "n countries": gaps.count(),
})
summary["z-score Belgium"] = (summary["Belgium gap"] - summary["EU mean gap"]) / summary["EU std"]
summary = summary.reindex(categories.values())
print("ANALYSIS 2 - gap (60+ minus under 30), Belgium vs EU countries, 2020")
print(summary.round(2).to_string())

# Figure 2: housing gap for every country, Belgium highlighted
cat = "Housing & energy"
h = gaps[cat].dropna().sort_values()
colors = ["#C44E52" if c == "Belgium" else "#999999" for c in h.index]
fig, ax = plt.subplots(figsize=(8, 7))
ax.barh(h.index, h.values, color=colors)
ax.axvline(h.mean(), color="black", linestyle="--", label=f"EU average ({h.mean():.0f})")
ax.set_xlabel("Gap in housing share: 60+ minus under 30 (per mille)")
ax.set_title("Housing & energy: age gap per country, 2020 (Belgium in red)")
ax.legend()
plt.tight_layout()
plt.savefig("figures/fig2_housing_gap_by_country.pdf")
plt.savefig("figures/fig2_housing_gap_by_country.png", dpi=150)
plt.close()

# Figure 3: z-score of Belgium for every category
z = summary["z-score Belgium"]
fig, ax = plt.subplots(figsize=(8, 6))
ax.barh(z.index, z.values, color=["#C44E52" if abs(v) > 1 else "#4C72B0" for v in z.values])
ax.axvline(0, color="black")
for v in (-1, 1):
    ax.axvline(v, color="grey", linestyle=":")
ax.invert_yaxis()
ax.set_xlabel("z-score of Belgium's age gap (0 = EU average)")
ax.set_title("How unusual is Belgium's young-vs-old gap? (red = more than 1 std away)")
plt.tight_layout()
plt.savefig("figures/fig3_belgium_zscores.pdf")
plt.savefig("figures/fig3_belgium_zscores.png", dpi=150)
plt.close()
