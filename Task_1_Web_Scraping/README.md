
# Web Scraping and Data Analysis

## Project Overview

This project was developed as part of the CodeAlpha Data Analytics Internship.

The objective is to collect publicly available book information from Books to Scrape using Python web scraping libraries, transform the extracted information into a structured dataset, and perform basic exploratory data analysis.

## Technologies Used

- Python 3.11
- Requests
- BeautifulSoup
- Pandas
- Matplotlib

## Dataset Information

The dataset contains 1,000 book records collected from 50 catalogue pages.

The following attributes were extracted:

- Product Name
- Price GBP
- Rating
- Availability
- Product URL

## Project Structure

CodeAlpha_Web_Scraping/
│
├── scraper.py
├── data_analysis.py
├── visualizations.py
├── books_dataset.csv
├── requirements.txt
├── README.md
│
└── visualizations/
    ├── price_distribution.png
    ├── rating_distribution.png
    └── average_price_by_rating.png

## Project Workflow

### 1. Web Scraping

Used Requests to retrieve webpage content and BeautifulSoup to extract book information from the website.

### 2. Data Collection

Collected 1,000 book records across 50 catalogue pages.

### 3. Data Cleaning and Validation

Checked for missing values, duplicate records and appropriate data types.

### 4. Exploratory Data Analysis

Calculated descriptive statistics, including average price, median price, minimum price and maximum price.

### 5. Data Visualization

Created three visualizations:

- Distribution of Book Prices
- Distribution of Book Ratings
- Average Book Price by Rating

## Key Findings

- Total books collected: 1,000
- Average book price: £35.07
- Median book price: £35.98
- Minimum book price: £10.00
- Maximum book price: £59.99
- Missing values: 0
- Duplicate records: 0

## How to Run the Project

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies using:

   pip install -r requirements.txt

4. Run the scraper:

   python scraper.py

5. Run data quality analysis:

   python data_analysis.py

6. Generate visualizations:

   python visualizations.py

## Data Source

Books to Scrape: https://books.toscrape.com/

This is a practice website designed for web scraping exercises.

## Internship

CodeAlpha - Data Analytics Internship

## Author

Mann Shah
