import matplotlib.pyplot as plt


def rating_distribution(df):
    """Plot rating distribution"""

    plt.figure(figsize=(8, 5))

    plt.hist(df["Rating"], bins=10)

    plt.title("IMDb Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Number of Movies")

    plt.savefig("output/rating_distribution.png")

    plt.show()


def plot_movies_per_year(df):
    """Plot movies released per year"""

    year_count = df.groupby("Year").size()

    plt.figure(figsize=(10, 5))

    year_count.plot(kind="bar")

    plt.title("Movies Released Per Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Movies")

    plt.tight_layout()

    plt.savefig("output/movies_per_year.png")

    plt.show()


def top_movies(df):
    """Plot Top 10 Movies"""

    top10 = df.sort_values(
        by="Rating",
        ascending=False
    ).head(10)

    plt.figure(figsize=(10, 6))

    plt.barh(
        top10["Title"],
        top10["Rating"]
    )

    plt.title("Top 10 Rated Movies")
    plt.xlabel("IMDb Rating")
    plt.ylabel("Movie")

    plt.tight_layout()

    plt.savefig("output/top_movies.png")

    plt.show()