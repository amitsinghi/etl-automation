from reader import read_source, read_schema
from logger import get_logger
import validator

def main():
    logger = get_logger()
    logger.info("=== Starting validation process ===")

    df = read_source()
    schema_df = read_schema()

    validator.validate_column_presence(df, schema_df, logger)
    validator.validate_datatypes(df, schema_df, logger)
    validator.validate_length(df, schema_df, logger)
    validator.validate_nullability(df, schema_df, logger)
    validator.validate_primary_key(df, schema_df, logger)
    validator.validate_uniqueness(df, schema_df, logger)

    logger.info("=== Validation process completed ===")

if __name__ == "__main__":
    main()