# IMDb Analysis Using Web Scraping

## Project Overview

This project scrapes movie data from the IMDb Top Movies page using Python. The scraped data is cleaned, analyzed, and visualized to gain insights into movie ratings and trends.

---

## Features

- Web Scraping using Requests & BeautifulSoup
- Data Cleaning using Pandas
- Exploratory Data Analysis (EDA)
- Data Visualization using Matplotlib
- CSV Export
- Modular Python Project

---

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- Matplotlib
- NumPy

---

## Project Structure

```
IMDb-Analysis/
│
├── data/
│   ├── raw_data.csv
│   └── cleaned_data.csv
│
├── output/
│   ├── rating_distribution.png
│   ├── movies_per_year.png
│   ├── top_movies.png
│   └── top_movies.csv
│
├── scraper.py
├── analysis.py
├── visualization.py
├── utils.py
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/vinayakparte5121/imdb_analysis_using_web_scraping.git
```

Move to the project folder

```bash
cd IMDb-Analysis
```

Install the required libraries

```bash
pip install -r requirements.txt
```

Run the project

```bash
python main.py
```

---

## Workflow

```
IMDb Website
      │
      ▼
Scraper
      │
      ▼
raw_data.csv
      │
      ▼
Data Cleaning
      │
      ▼
cleaned_data.csv
      │
      ▼
Data Analysis
      │
      ▼
Visualization
      │
      ▼
Output Files
```

---

## Analysis Performed

- Average IMDb Rating
- Top 10 Highest Rated Movies
- Movies Released Per Year
- Runtime Statistics

---

## Visualizations

- IMDb Rating Distribution
- Movies Released Per Year
- Top 10 Highest Rated Movies

---

## Output

The project generates:

- `data/raw_data.csv`
- `data/cleaned_data.csv`
- `output/top_movies.csv`
- `output/rating_distribution.png`
- `output/movies_per_year.png`
- `output/top_movies.png`

---

## Future Improvements

- Add Genre Analysis
- Scrape Multiple IMDb Pages
- Use Selenium for Dynamic Content
- Store Data in SQL Database
- Build an Interactive Dashboard using Streamlit

---

## 👤 Author

**Vinayak Parte**

- GitHub: https://github.com/vinayakparte5121
