import pandas as pd

def to_bool(val):
    return str(val).strip().upper() == "TRUE"

def validate_column_presence(df, schema_df, logger):
    logger.info("Running column presence validation...")
    for col in schema_df['column_name']:
        if col not in df.columns:
            logger.error(f"❌ Missing column: {col}")
        else:
            logger.info(f"✅ Column present: {col}")

def validate_datatypes(df, schema_df, logger):
    logger.info("Running data type validation...")
    for _, row in schema_df.iterrows():
        col = row['column_name']
        if col in df.columns:
            actual_dtype = str(df[col].dtype)
            expected_dtype = str(row['dtype'])
            if actual_dtype != expected_dtype:
                logger.error(f"❌ Column {col} dtype mismatch: expected {expected_dtype}, got {actual_dtype}")
            else:
                logger.info(f"✅ Column {col} dtype matches expected {expected_dtype}")

def validate_length(df, schema_df, logger):
    logger.info("Running column length validation...")
    for _, row in schema_df.iterrows():
        col = row['column_name']
        if col in df.columns and pd.api.types.is_object_dtype(df[col]) and row['max_length']:
            max_len = df[col].astype(str).map(len).max()
            if max_len > int(row['max_length']):
                logger.error(f"❌ Column {col} exceeds max length {row['max_length']} (found {max_len})")
            else:
                logger.info(f"✅ Column {col} length check passed (max {max_len})")

def validate_nullability(df, schema_df, logger):
    logger.info("Running nullability validation...")
    for _, row in schema_df.iterrows():
        col = row['column_name']
        if col in df.columns:
            if not to_bool(row['nullable']) and df[col].isnull().any():
                logger.error(f"❌ Column {col} has NULLs but should be NOT NULL")
            else:
                logger.info(f"✅ Column {col} nullability check passed")

def validate_primary_key(df, schema_df, logger):
    logger.info("Running primary key validation...")
    for _, row in schema_df.iterrows():
        col = row['column_name']
        if col in df.columns and to_bool(row['primary_key']):
            if df[col].isnull().any():
                logger.error(f"❌ Primary key {col} contains NULLs")
            elif df[col].duplicated().any():
                logger.error(f"❌ Primary key {col} has duplicates")
            else:
                logger.info(f"✅ Primary key {col} is valid")

def validate_uniqueness(df, schema_df, logger):
    logger.info("Running uniqueness validation...")
    for _, row in schema_df.iterrows():
        col = row['column_name']
        if col in df.columns and to_bool(row['unique']):
            if df[col].duplicated().any():
                logger.error(f"❌ Column {col} should be unique but has duplicates")
            else:
                logger.info(f"✅ Column {col} uniqueness check passed")