import pandas as pd
import os


def create_folders():
    """Create required folders"""

    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)


def save_csv(df, filepath):
    """Save DataFrame as CSV"""

    df.to_csv(filepath, index=False)

    print(f"Data saved to {filepath}")


def load_csv(filepath):
    """Load CSV file"""

    return pd.read_csv(filepath)


def convert_runtime(runtime):
    """Convert runtime to integer"""

    if pd.isna(runtime):
        return None

    runtime = runtime.replace("min", "").strip()

    return int(runtime)


def convert_votes(votes):
    """Convert votes to integer"""

    if pd.isna(votes):
        return None

    votes = votes.replace(",", "")

    return int(votes)


def clean_text(text):
    """Remove extra spaces"""

    if pd.isna(text):
        return ""

    return text.strip()

def convert_runtime(runtime):
    """Convert runtime to minutes"""

    if runtime is None:
        return None

    runtime = runtime.lower()

    hours = 0
    minutes = 0

    if "h" in runtime:
        hours = int(runtime.split("h")[0])

    if "m" in runtime:
        minutes = int(runtime.split("h")[1].replace("m", "").strip())

    return hours * 60 + minutes


def convert_votes(votes):
    """Convert IMDb votes into integer"""

    if votes is None:
        return None

    votes = votes.strip().upper()

    if votes.endswith("M"):
        return int(float(votes[:-1]) * 1000000)

    elif votes.endswith("K"):
        return int(float(votes[:-1]) * 1000)

    else:
        return int(votes.replace(",", ""))