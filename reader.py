import pandas as pd
import json

with open("config.json") as f:
    config = json.load(f)

def read_source():
    return pd.read_csv(config["SOURCE_FILE"])

def read_schema():
    return pd.read_csv(config["SCHEMA_FILE"])