"""Probe whether urllib can fetch the MNIST gz mirror (curl could)."""
import gzip
import urllib.request

URL = 'https://storage.googleapis.com/cvdf-datasets/mnist/train-images-idx3-ubyte.gz'
try:
    with urllib.request.urlopen(URL, timeout=60) as r:
        data = r.read()
    print('urllib bytes:', len(data), 'magic:', data[:2])
    if data[:2] == b'\x1f\x8b':
        dec = gzip.decompress(data)
        print('decompressed:', len(dec))
except Exception as e:
    print('urllib failed:', type(e).__name__, str(e)[:200])
