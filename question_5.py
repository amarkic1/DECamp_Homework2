import duckdb
import requests
import gzip
import os


BASE_URL = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download"
DATA_DIR = "data"

def download_file(url, local_path):
    """Download a file from URL to local path"""
    print(f"Downloading {url}...")
    response = requests.get(url, stream=True)
    response.raise_for_status()
    with open(local_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

def decompress_gzip(gz_path, csv_path):
    """Decompress a .gz file to a .csv file"""
    print(f"Decompressing to {csv_path}...")
    with gzip.open(gz_path, 'rb') as f_in:
        with open(csv_path, 'wb') as f_out:
            content = f_in.read()
            f_out.write(content)

# Create data directory
os.makedirs(DATA_DIR, exist_ok=True)

# Download yellow taxi data for March 2021
taxi_type = "yellow"
year = 2021
month = 3
filename = f"{taxi_type}_tripdata_{year}-{month:02d}"

gz_path = os.path.join(DATA_DIR, f"{filename}.csv.gz")
csv_path = os.path.join(DATA_DIR, f"{filename}.csv")

# Download if not already downloaded
if not os.path.exists(gz_path):
    url = f"{BASE_URL}/{taxi_type}/{filename}.csv.gz"
    download_file(url, gz_path)

# Decompress if not already decompressed
if not os.path.exists(csv_path):
    decompress_gzip(gz_path, csv_path)

# Use DuckDB to count rows
row_count = duckdb.sql(f"""
    SELECT COUNT(*) as cnt
    FROM '{csv_path}'
""").fetchone()[0]

print(f"\nQuestion 5: Rows for Yellow Taxi March 2021")
print(f"{filename}.csv: {row_count:,} rows")
print(f"\nAnswer options: 1,428,092 | 706,911 | 1,925,152 | 2,561,031")

# Answer: 1,928,152
