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
    print(f"Downloaded to {local_path}")

def decompress_gzip(gz_path, csv_path):
    """Decompress a .gz file to a .csv file"""
    print(f"Decompressing {gz_path}...")
    with gzip.open(gz_path, 'rb') as f_in:
        with open(csv_path, 'wb') as f_out:
            content = f_in.read()
            f_out.write(content)
    print(f"Decompressed to {csv_path}")

def get_file_size_mib(file_path):
    """Get file size in MiB (mebibytes)"""
    size_bytes = os.path.getsize(file_path)
    size_mib = size_bytes / (1024 * 1024)
    return size_mib

# Create data directory if it doesn't exist
os.makedirs(DATA_DIR, exist_ok=True)

# Download yellow taxi data for December 2020
taxi_type = "yellow"
year = "2020"
month = "12"
filename = f"{taxi_type}_tripdata_{year}-{month}"

gz_url = f"{BASE_URL}/{taxi_type}/{filename}.csv.gz"
gz_path = os.path.join(DATA_DIR, f"{filename}.csv.gz")
csv_path = os.path.join(DATA_DIR, f"{filename}.csv")

# Download if not already downloaded
if not os.path.exists(gz_path):
    download_file(gz_url, gz_path)

# Decompress if not already decompressed
if not os.path.exists(csv_path):
    decompress_gzip(gz_path, csv_path)

# Get file size
file_size = get_file_size_mib(csv_path)
print(f"\nQuestion 1: Uncompressed file size of {filename}.csv")
print(f"File size: {file_size:.1f} MiB")
print(f"\nAnswer options: 128.3 MiB, 134.5 MiB, 364.7 MiB, 692.6 MiB")

# Answer: 128.3 MiB
