"""Clean the raw Titanic file and engineer the fields used by SQL, the notebook and Power BI.

Run from the repository root:  python src/prepare_data.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "titanic.csv"
OUT = ROOT / "data" / "processed" / "passengers.csv"

PORTS = {"C": "Cherbourg", "Q": "Queenstown", "S": "Southampton"}
CLASSES = {1: "1st", 2: "2nd", 3: "3rd"}
AGE_BINS = [0, 12, 18, 35, 60, np.inf]
AGE_LABELS = ["Child (0-11)", "Teen (12-17)", "Young adult (18-34)",
              "Adult (35-59)", "Senior (60+)"]
FARE_BINS = [0, 8, 15, 30, np.inf]
FARE_LABELS = ["Under 8", "8 to 14.99", "15 to 29.99", "30 and over"]


def add_title(df):
    """Pull the honorific out of 'Surname, Title. Given names'."""
    title = df["Name"].str.extract(r",\s*([^.]+)\.", expand=False).str.strip()
    title = title.replace({"Mlle": "Miss", "Ms": "Miss", "Mme": "Mrs"})
    df["Title"] = title.where(title.isin(["Mr", "Mrs", "Miss", "Master"]), "Other")


def add_age(df):
    """Keep the recorded age, flag gaps, and estimate them in a separate column.

    Age analysis uses only recorded ages, so estimates never create a false peak.
    """
    df["AgeStatus"] = np.where(df["Age"].isna(), "Missing", "Recorded")
    estimate = df.groupby(["Title", "Pclass"])["Age"].transform("median")
    df["AgeEstimated"] = df["Age"].fillna(estimate).fillna(df["Age"].median())

    group = pd.cut(df["Age"], AGE_BINS, right=False, labels=AGE_LABELS)
    df["AgeGroup"] = group.astype(object).fillna("Unknown")
    order = {label: i for i, label in enumerate(AGE_LABELS + ["Unknown"], 1)}
    df["AgeGroupSort"] = df["AgeGroup"].map(order)


def add_family(df):
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
    df["FamilyType"] = np.select(
        [df["FamilySize"] == 1, df["FamilySize"] <= 4],
        ["Solo", "Small (2-4)"], default="Large (5+)")
    df["FamilyTypeSort"] = df["FamilyType"].map(
        {"Solo": 1, "Small (2-4)": 2, "Large (5+)": 3})


def add_fare(df):
    """Fare is the price of a whole ticket, so divide it by the people sharing it.

    Only passengers in this file can be counted, so shares are an upper estimate.
    """
    df["TicketSize"] = df.groupby("Ticket")["PassengerId"].transform("size")
    df["FarePerPerson"] = (df["Fare"] / df["TicketSize"]).round(4)

    paid = df["FarePerPerson"].where(df["FarePerPerson"] > 0)
    band = pd.cut(paid, FARE_BINS, right=False, labels=FARE_LABELS)
    df["FareBand"] = band.astype(object).fillna("No fare recorded")
    order = {label: i for i, label in enumerate(FARE_LABELS + ["No fare recorded"], 1)}
    df["FareBandSort"] = df["FareBand"].map(order)


def prepare(raw):
    df = raw.copy()
    df["SurvivalStatus"] = df["Survived"].map({0: "Did not survive", 1: "Survived"})
    df["PassengerClass"] = df["Pclass"].map(CLASSES)
    df["Sex"] = df["Sex"].str.title()
    df["Port"] = df["Embarked"].map(PORTS).fillna("Unknown")
    # Cabin is about 77% empty: keep only the deck letter and whether it exists.
    df["Deck"] = df["Cabin"].str[0].fillna("Unknown")
    df["CabinRecorded"] = np.where(df["Cabin"].isna(), "No", "Yes")
    add_title(df)
    add_age(df)
    add_family(df)
    add_fare(df)
    return df.drop(columns=["Cabin", "Embarked"])


def check(raw, df):
    """Stop the pipeline if an assumption about the data no longer holds."""
    assert len(df) == len(raw), "rows were lost or duplicated"
    assert df["PassengerId"].is_unique, "duplicate PassengerId"
    assert df["Survived"].isin([0, 1]).all(), "Survived must be 0 or 1"
    assert df["Pclass"].isin([1, 2, 3]).all(), "unexpected class"
    assert df["Sex"].isin(["Male", "Female"]).all(), "unexpected sex value"
    assert df["Age"].dropna().between(0, 100).all(), "age out of range"
    assert (df["Fare"] >= 0).all(), "negative fare"
    required = df.columns.drop("Age")  # Age is deliberately left blank when unknown
    assert not df[required].isna().any().any(), "unexpected missing values"


def main():
    raw = pd.read_csv(RAW)
    df = prepare(raw)
    check(raw, df)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Wrote {len(df)} rows x {df.shape[1]} columns to {OUT.relative_to(ROOT)}")
    print("Missing in raw data:", raw.isna().sum()[lambda s: s > 0].to_dict())


if __name__ == "__main__":
    main()
