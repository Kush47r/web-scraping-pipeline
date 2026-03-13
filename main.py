import logging
from scraper import scrape_quotes
from transform import transform
from loader import load

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def run_pipeline():
    logger.info("=" * 50)
    logger.info("STARTING WEB SCRAPING PIPELINE")
    logger.info("=" * 50)

    # Step 1: Extract
    logger.info("STEP 1: Extracting data from quotes.toscrape.com...")
    raw_data = scrape_quotes()

    if not raw_data:
        logger.error("No data scraped. Exiting pipeline.")
        return

    # Step 2: Transform
    logger.info("STEP 2: Transforming and cleaning data...")
    clean_df = transform(raw_data)

    # Step 3: Load
    logger.info("STEP 3: Loading data into MySQL...")
    load(clean_df)

    logger.info("=" * 50)
    logger.info("PIPELINE COMPLETE")
    logger.info("=" * 50)

if __name__ == "__main__":
    run_pipeline()
