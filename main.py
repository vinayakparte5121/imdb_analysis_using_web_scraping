from scraper import scrape_movies, save_raw_data
from analysis import (
    load_data,
    clean_data,
    total_movies,
    average_rating,
    highest_rated,
    lowest_rated,
    runtime_statistics,
    save_clean_data,
)


from visualization import (
    rating_distribution,
    plot_movies_per_year,
    top_movies,
)


from utils import create_folders


URL = "https://www.imdb.com/chart/top/"


def main():

    # Create required folders
    create_folders()

    print("Scraping IMDb...")

    # Scrape movie data
    df = scrape_movies(URL)

    if df.empty:
        print("No movies found. Scraping failed.")
        return

    # Save raw data
    save_raw_data(df)

    print("Cleaning Data...")

    # Load and clean data
    df = load_data()
    df = clean_data(df)

    # Save cleaned data
    save_clean_data(df)

    print("\nAnalysis Results")
    print("-" * 30)

    print("Total Movies :", total_movies(df))
    print("Average Rating :", average_rating(df))

    print("\nRuntime Statistics")
    print(runtime_statistics(df))

    print("\nTop 10 Movies")
    top10 = highest_rated(df)
    print(top10)

    print("\nLowest Rated Movies")
    print(lowest_rated(df))

    top10.to_csv(
        "output/top_movies.csv",
        index=False
    )

    rating_distribution(df)
    plot_movies_per_year(df)
    top_movies(df)

    # Create visualizations
    rating_distribution(df)
    plot_movies_per_year(df)
    top_movies(df)

    print("\nProject Completed Successfully.")


if __name__ == "__main__":
    main()