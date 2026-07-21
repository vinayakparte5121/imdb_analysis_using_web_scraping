from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from bs4 import BeautifulSoup
import pandas as pd
import time
import os


def get_page(url):
    """Download IMDb page"""

    options = Options()

    # Uncomment if you want to run without opening Chrome
    # options.add_argument("--headless=new")

    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(url)

    time.sleep(8)

    html = driver.page_source

    driver.quit()

    return BeautifulSoup(html, "html.parser")


def parse_movie(movie):
    """Extract movie details"""

    # Movie Title
    title = movie.find("h4", class_="ipc-title__text")
    title = title.get_text(strip=True) if title else None

    # Year and Runtime
    metadata = movie.select(".cli-title-metadata .ipc-inline-list__item")

    year = metadata[0].get_text(strip=True) if len(metadata) > 0 else None
    runtime = metadata[1].get_text(strip=True) if len(metadata) > 1 else None

    # IMDb Rating
    rating = movie.find("span", class_="ipc-rating-star--rating")
    rating = rating.get_text(strip=True) if rating else None

    # Vote Count
    votes = movie.find("span", class_="ipc-rating-star--voteCount")
    votes = votes.get_text(strip=True).replace("(", "").replace(")", "") if votes else None

    return {
        "Title": title,
        "Year": year,
        "Rating": rating,
        "Runtime": runtime,
        "Votes": votes
    }


def scrape_movies(url):
    """Scrape all movies"""

    soup = get_page(url)

    movies = soup.find_all(
        "li",
        class_="ipc-metadata-list-summary-item"
    )

    print("Movies Found:", len(movies))

    data = []

    for movie in movies:
        data.append(parse_movie(movie))

    df = pd.DataFrame(data)

    print(df.head())

    return df


def save_raw_data(df):
    """Save raw data"""

    os.makedirs("data", exist_ok=True)

    df.to_csv("data/raw_data.csv", index=False)

    print("Raw data saved successfully.")