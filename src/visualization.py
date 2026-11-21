from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

CLEAN_PATH = Path("data/clean/countries_clean.csv")
FIG_DIR = Path("figures")

sns.set_theme(style="darkgrid")


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG_DIR / name, dpi=150)
    plt.close(fig)
    print(f"saved figures/{name}")


def plot_population_hist(df):
    """Histogram: distribution of population (log scale because of heavy skew)."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=df[df["population"] > 0], x="population", bins=30, log_scale=True, kde=True)
    ax.set_title("Distribution of Country Population (log scale)")
    ax.set_xlabel("Population (log scale)")
    ax.set_ylabel("Number of countries")
    save(fig, "01_population_histogram.png")


def plot_region_bar(df):
    """Bar chart: number of countries/territories per region."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.countplot(df, x="region")
    ax.set_title("Number of Countries and Territories per Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Count")
    save(fig, "02_region_bar_chart.png")


def plot_top_density_bar(df, n=8):
    """Bar chart: top-N most densely populated countries/territories."""
    data = df[(df["population"] > 0) & (df["area_km2"] > 0)].copy()
    data["density"] = data["population"] / data["area_km2"]
    top = data.sort_values("density", ascending=False)[:n]

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.bar(top["name_common"], top["density"])
    ax.set_title(f"Top {n} Most Densely Populated Countries and Territories")
    ax.set_xlabel("(Country)")
    ax.set_ylabel("(People per km2)")
    save(fig, "03_top_density_bar_chart.png")


def plot_area_population_scatter(df):
    """Scatter plot: relation between area and population, colored by region."""
    data = df[(df["population"] > 0) & (df["area_km2"] > 0)]
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.scatterplot(data=data, x="area_km2", y="population", hue="region")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title("Area vs Population (log-log)")
    ax.set_xlabel("Area in km2 (log scale)")
    ax.set_ylabel("Population (log scale)")
    save(fig, "04_area_population_scatter.png")


def plot_language_diversity_bar(df):
    """Bar chart: total number of languages (summed over countries), by region."""
    fig, ax = plt.subplots(figsize=(8, 5))
    x = df.groupby("region")["n_languages"].sum().index
    y = df.groupby("region")["n_languages"].sum()
    ax.bar(x, y)
    
    ax.set_title("Total Number of Languages by Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Number of languages (summed over countries)")
    save(fig, "05_language_diversity_bar_chart.png")


if __name__ == "__main__":
    df = pd.read_csv(CLEAN_PATH, keep_default_na=False, na_values=[""])
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    plot_population_hist(df)
    plot_region_bar(df)
    plot_top_density_bar(df)
    plot_area_population_scatter(df)
    plot_language_diversity_bar(df)