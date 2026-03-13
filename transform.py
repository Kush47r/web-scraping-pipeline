import pandas as pd
import logging

logger = logging.getLogger(__name__)

def transform(raw_quotes: list) -> pd.DataFrame:
    """Clean and transform raw scraped data into a structured DataFrame."""

    logger.info("Starting data transformation...")

    df = pd.DataFrame(raw_quotes)

    # 1. Drop duplicates
    before = len(df)
    df.drop_duplicates(subset=["text"], inplace=True)
    logger.info(f"Removed {before - len(df)} duplicate quotes.")

    # 2. Strip whitespace from all string columns
    for col in ["text", "author", "tags"]:
        df[col] = df[col].str.strip()

    # 3. Remove surrounding quote symbols from text (e.g. \u201c \u201d)
    df["text"] = df["text"].str.replace(r"^[\u201c\u201d\u2018\u2019\"\']", "", regex=True)
    df["text"] = df["text"].str.replace(r"[\u201c\u201d\u2018\u2019\"\']$", "", regex=True)

    # 4. Drop rows with missing critical fields
    before = len(df)
    df.dropna(subset=["text", "author"], inplace=True)
    logger.info(f"Removed {before - len(df)} rows with null text/author.")

    # 5. Add derived column: tag count
    df["tag_count"] = df["tags"].apply(lambda x: len(x.split(",")) if x else 0)

    # 6. Normalize author names (title case)
    df["author"] = df["author"].str.title()

    # 7. Reset index
    df.reset_index(drop=True, inplace=True)

    logger.info(f"Transformation complete. {len(df)} clean records ready.")
    return df
