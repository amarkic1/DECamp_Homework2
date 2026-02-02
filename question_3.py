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

def ensure_file_exists(taxi_type, year, month):
    """Download and decompress file if it doesn't exist, return csv path"""
    filename = f"{taxi_type}_tripdata_{year}-{month:02d}"
    gz_path = os.path.join(DATA_DIR, f"{filename}.csv.gz")
    csv_path = os.path.join(DATA_DIR, f"{filename}.csv")

    if not os.path.exists(csv_path):
        if not os.path.exists(gz_path):
            url = f"{BASE_URL}/{taxi_type}/{filename}.csv.gz"
            download_file(url, gz_path)
        decompress_gzip(gz_path, csv_path)

    return csv_path

# Create data directory
os.makedirs(DATA_DIR, exist_ok=True)

# Download all yellow taxi files for 2020 and count rows
taxi_type = "yellow"
year = 2020
total_rows = 0

print(f"Counting rows for {taxi_type} taxi data in {year}...\n")

for month in range(1, 13):
    csv_path = ensure_file_exists(taxi_type, year, month)

    # Use DuckDB to count rows
    row_count = duckdb.sql(f"""
        SELECT COUNT(*) as cnt
        FROM '{csv_path}'
    """).fetchone()[0]

    print(f"  {taxi_type}_tripdata_{year}-{month:02d}.csv: {row_count:,} rows")
    total_rows += row_count

print(f"\nQuestion 3: Total rows for Yellow Taxi 2020")
print(f"Total: {total_rows:,} rows")
print(f"\nAnswer options: 13,537,299 | 24,648,499 | 18,324,219 | 29,430,127")

# Answer: 24,648,499