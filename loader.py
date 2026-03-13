import mysql.connector
import pandas as pd
import logging
from config import DB_CONFIG

logger = logging.getLogger(__name__)

def get_connection():
    """Create and return a MySQL connection."""
    return mysql.connector.connect(**DB_CONFIG)

def create_table(cursor):
    """Create the quotes table if it doesn't exist."""
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id          INT AUTO_INCREMENT PRIMARY KEY,
            text        TEXT          NOT NULL,
            author      VARCHAR(255)  NOT NULL,
            tags        VARCHAR(500),
            tag_count   INT           DEFAULT 0,
            scraped_at  TIMESTAMP     DEFAULT CURRENT_TIMESTAMP
        )
    """)
    logger.info("Table 'quotes' ready.")

def load(df: pd.DataFrame):
    """Load cleaned DataFrame into MySQL."""
    conn   = get_connection()
    cursor = conn.cursor()

    create_table(cursor)

    # Clear old data before loading fresh batch
    cursor.execute("TRUNCATE TABLE quotes")
    logger.info("Cleared existing data from table.")

    insert_query = """
        INSERT INTO quotes (text, author, tags, tag_count)
        VALUES (%s, %s, %s, %s)
    """

    records = list(df[["text", "author", "tags", "tag_count"]].itertuples(index=False, name=None))

    cursor.executemany(insert_query, records)
    conn.commit()

    logger.info(f"Successfully loaded {cursor.rowcount} records into MySQL.")

    cursor.close()
    conn.close()
