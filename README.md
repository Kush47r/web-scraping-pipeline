# Web Scraping Data Pipeline

An end-to-end web scraping pipeline that extracts quote data from [quotes.toscrape.com](http://quotes.toscrape.com), cleans and transforms it using Pandas, and loads it into a MySQL database.

## Pipeline Architecture

```
Extract (BeautifulSoup)  →  Transform (Pandas)  →  Load (MySQL)
     scraper.py                transform.py           loader.py
```

## Features

- Multi-page scraping with automatic pagination
- Retry handling and request error logging
- 6+ data cleaning steps (deduplication, null removal, type normalization)
- Derived column generation (tag count per quote)
- Bulk insert into MySQL with table auto-creation
- Modular, production-style code structure

## Tech Stack

| Layer     | Technology                  |
|-----------|-----------------------------|
| Scraping  | Python, BeautifulSoup, Requests |
| Transform | Pandas                      |
| Storage   | MySQL                       |

## Project Structure

```
web_scraping_pipeline/
├── main.py          # Pipeline entry point
├── scraper.py       # Extraction layer
├── transform.py     # Transformation & cleaning layer
├── loader.py        # MySQL loading layer
├── config.py        # Database configuration
├── requirements.txt # Dependencies
└── README.md
```

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create MySQL database
```sql
CREATE DATABASE scraping_db;
```

### 3. Update config.py with your MySQL credentials
```python
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",
    "password": "your_password",
    "database": "scraping_db"
}
```

### 4. Run the pipeline
```bash
python main.py
```

## Sample Output

```
2024-01-15 10:23:01 - INFO - STARTING WEB SCRAPING PIPELINE
2024-01-15 10:23:01 - INFO - STEP 1: Extracting data from quotes.toscrape.com...
2024-01-15 10:23:02 - INFO - Scraping page 1
2024-01-15 10:23:03 - INFO - Scraping page 2
...
2024-01-15 10:23:08 - INFO - Total quotes scraped: 100
2024-01-15 10:23:08 - INFO - STEP 2: Transforming and cleaning data...
2024-01-15 10:23:08 - INFO - Removed 0 duplicate quotes.
2024-01-15 10:23:08 - INFO - Transformation complete. 100 clean records ready.
2024-01-15 10:23:08 - INFO - STEP 3: Loading data into MySQL...
2024-01-15 10:23:08 - INFO - Successfully loaded 100 records into MySQL.
2024-01-15 10:23:08 - INFO - PIPELINE COMPLETE
```

## Author

Kushagra Upadhyaya — [GitHub](https://github.com/Kush47r) | [LinkedIn](https://www.linkedin.com/in/kushagra-upadhyaya-ba1363262/)
