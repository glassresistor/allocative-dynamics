"""Debug: what do the mirrors actually return for train-labels-idx1-ubyte?"""
import gzip
import subprocess

urls = [
    'https://ossci-datasets.s3.amazonaws.com/mnist/train-labels-idx1-ubyte.gz',
    'https://storage.googleapis.com/cvdf-datasets/mnist/train-labels-idx1-ubyte.gz',
]
for u in urls:
    out = subprocess.run(['curl', '-sL', '--max-time', '45', u], capture_output=True, timeout=60)
    d = out.stdout
    print(u.split('/')[-2], 'bytes:', len(d), 'magic:', d[:2])
    if d[:2] == b'\x1f\x8b':
        dec = gzip.decompress(d)
        n = int.from_bytes(dec[4:8], 'big')
        print('   decompressed:', len(dec), 'header rows:', n, 'expected tail ok:', len(dec) - 16 == n)
    else:
        print('   head:', d[:120])
