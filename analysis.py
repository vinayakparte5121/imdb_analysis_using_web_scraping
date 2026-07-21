import pandas as pd
from utils import convert_runtime, convert_votes


def load_data():
    """Load raw data"""

    return pd.read_csv("data/raw_data.csv")


def clean_data(df):
    """Clean the dataset"""

    df.drop_duplicates(inplace=True)

    df.dropna(subset=["Title", "Rating"], inplace=True)

    df["Rating"] = df["Rating"].astype(float)

    df["Runtime"] = df["Runtime"].apply(convert_runtime)

    df["Votes"] = df["Votes"].apply(convert_votes)

    return df


def average_rating(df):
    """Calculate average IMDb rating"""

    return round(df["Rating"].mean(), 2)


def highest_rated(df):
    """Top 10 highest rated movies"""

    return df.sort_values(
        by="Rating",
        ascending=False
    ).head(10)


def movies_per_year(df):
    """Count movies released each year"""

    return df.groupby("Year").size()

import pandas as pd


def load_data():
    """Load raw data"""
    return pd.read_csv("data/raw_data.csv")


def clean_data(df):
    """Clean the dataset"""

    df.drop_duplicates(inplace=True)

    # Remove rows only if Title or Rating is missing
    df.dropna(subset=["Title", "Rating"], inplace=True)

    df["Rating"] = df["Rating"].astype(float)

    return df


def total_movies(df):
    """Return total number of movies"""
    return len(df)


def average_rating(df):
    """Calculate average IMDb rating"""
    return round(df["Rating"].mean(), 2)


def highest_rated(df):
    """Top 10 highest rated movies"""
    return df.sort_values(
        by="Rating",
        ascending=False
    ).head(10)


def lowest_rated(df):
    """Bottom 10 rated movies"""
    return df.sort_values(
        by="Rating",
        ascending=True
    ).head(10)


def movies_per_year(df):
    """Count movies released each year"""
    return df.groupby("Year").size()


def runtime_statistics(df):
    """Runtime statistics"""
    return df["Runtime"].describe()


def save_clean_data(df):
    """Save cleaned data"""

    df.to_csv(
        "data/cleaned_data.csv",
        index=False
    )

    print("Cleaned data saved successfully.")
def runtime_statistics(df):
    """Runtime statistics"""

    return df["Runtime"].describe()

def lowest_rated(df):
    """Bottom 10 rated movies"""
    return df.sort_values(
        by="Rating",
        ascending=True
    ).head(10)


def total_movies(df):
    """Return total number of movies"""
    return len(df)


def save_clean_data(df):
    """Save cleaned data"""

    df.to_csv(
        "data/cleaned_data.csv",
        index=False
    )

    print("Cleaned data saved successfully.")