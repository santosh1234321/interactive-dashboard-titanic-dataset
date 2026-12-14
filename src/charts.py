"""Charts shared by the notebook and the images in the README.

Run from the repository root to refresh images/:  python src/charts.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed" / "passengers.csv"

BLUE, ORANGE, GREY, INK = "#2a78d6", "#eb6834", "#a9a8a2", "#0b0b0b"
SEX_COLOURS = {"Female": ORANGE, "Male": BLUE}
CLASS_ORDER = ["1st", "2nd", "3rd"]
AGE_ORDER = ["Child (0-11)", "Teen (12-17)", "Young adult (18-34)",
             "Adult (35-59)", "Senior (60+)", "Unknown"]
FAMILY_ORDER = ["Solo", "Small (2-4)", "Large (5+)"]
FARE_ORDER = ["Under 8", "8 to 14.99", "15 to 29.99", "30 and over"]
PORT_ORDER = ["Cherbourg", "Queenstown", "Southampton"]


def load():
    return pd.read_csv(DATA)


def rate_chart(df, x, order, title, hue=None, hue_order=None, min_n=1):
    """Survival-rate bars, each labelled with its rate and passenger count."""
    keys = [x] if hue is None else [x, hue]
    stats = df.groupby(keys)["Survived"].agg(["mean", "size"])
    series = hue_order or [None]
    colours = [BLUE] if hue is None else [
        SEX_COLOURS.get(name, colour) for name, colour in zip(series, [BLUE, ORANGE, GREY])]

    fig, ax = plt.subplots(figsize=(10, 4.8))
    width = 0.8 / len(series)
    for i, (name, colour) in enumerate(zip(series, colours)):
        for j, category in enumerate(order):
            key = category if name is None else (category, name)
            if key not in stats.index or stats.loc[key, "size"] < min_n:
                continue
            rate, n = stats.loc[key, "mean"] * 100, int(stats.loc[key, "size"])
            position = j - 0.4 + width * (i + 0.5)
            ax.bar(position, rate, width * 0.94, color=colour)
            ax.text(position, rate + 1.5, f"{rate:.0f}%\nn={n}", ha="center",
                    va="bottom", fontsize=8, color=INK)
    ax.axhline(df["Survived"].mean() * 100, color=INK, linewidth=1, linestyle="--")
    ax.text(len(order) - 0.5, df["Survived"].mean() * 100 + 1,
            f"all: {df['Survived'].mean():.0%}", ha="right", fontsize=8)
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels(order)
    ax.set_xlim(-0.5, len(order) - 0.5)
    ax.set_ylim(0, 118)
    ax.set_yticks(range(0, 101, 20))
    ax.set_ylabel("Survival rate (%)")
    ax.set_title(title, loc="left", fontweight="bold")
    if hue:
        ax.legend(handles=[Patch(color=c, label=n) for n, c in zip(series, colours)],
                  frameon=False, ncol=len(series), loc="upper right")
    sns.despine(ax=ax)
    fig.tight_layout()
    return fig


def class_and_sex(df):
    return rate_chart(df, "PassengerClass", CLASS_ORDER,
                      "Women survived more often in every class",
                      hue="Sex", hue_order=["Female", "Male"])


def age_and_sex(df):
    return rate_chart(df, "AgeGroup", AGE_ORDER,
                      "The gap between sexes nearly vanishes for children",
                      hue="Sex", hue_order=["Female", "Male"])


def family_size(df):
    return rate_chart(df, "FamilyType", FAMILY_ORDER,
                      "Small families did better than solo travellers and large families")


def fare_within_class(df):
    return rate_chart(df, "FareBand", FARE_ORDER,
                      "Within a class, paying more changed little (groups of 15+)",
                      hue="PassengerClass", hue_order=CLASS_ORDER, min_n=15)


def port_within_class(df):
    return rate_chart(df, "PassengerClass", CLASS_ORDER,
                      "Port differences within each class (groups of 15+)",
                      hue="Port", hue_order=PORT_ORDER, min_n=15)


CHARTS = {
    "01_class_and_sex": class_and_sex,
    "02_age_and_sex": age_and_sex,
    "03_family_size": family_size,
    "04_fare_within_class": fare_within_class,
    "05_port_within_class": port_within_class,
}


def main():
    plt.switch_backend("Agg")
    data = load()
    (ROOT / "images").mkdir(exist_ok=True)
    for name, chart in CHARTS.items():
        figure = chart(data)
        figure.savefig(ROOT / "images" / f"{name}.png", dpi=130)
        plt.close(figure)
        print("saved", name)


if __name__ == "__main__":
    main()
