"""Patient single-file MNIST fetcher with long backoff; populates mnist_cache/.
Usage: python3 fetch_mnist_patient.py <name>   (e.g. train-images-idx3-ubyte)
IDX headers: images=16 bytes, labels=8 bytes — validated on every attempt."""
import gzip
import subprocess
import sys
import time
from pathlib import Path

CACHE = Path('mnist_cache')
CACHE.mkdir(exist_ok=True)
S3 = 'https://ossci-datasets.s3.amazonaws.com/mnist/'
GCS = 'https://storage.googleapis.com/cvdf-datasets/mnist/'
YANN = 'http://yann.lecun.com/exdb/mnist/'

name = sys.argv[1]
hdr = 8 if 'labels' in name else 16
expect = next(v for k, v in [('train-images', 60000), ('train-labels', 60000),
                             ('test-images', 10000), ('test-labels', 10000)] if name.startswith(k))
urls = [S3 + name, GCS + name + '.gz', YANN + name + '.gz']

for attempt in range(6):
    for u in urls:
        try:
            out = subprocess.run(['curl', '-sL', '--max-time', '90', u],
                                 capture_output=True, timeout=120)
            data = out.stdout
            if len(data) < 500:
                continue
            if data[:2] == b'\x1f\x8b':
                data = gzip.decompress(data)
            n = int.from_bytes(data[4:8], 'big')
            if n != expect or len(data) - hdr < n * (784 if 'images' in name else 1):
                continue
            (CACHE / (name + '.idx')).write_bytes(data)
            print(f'OK {name}: rows={n} bytes={len(data)} attempt={attempt}')
            sys.exit(0)
        except Exception:
            pass
    time.sleep(20)
print('FAILED after all attempts:', name)
sys.exit(1)
