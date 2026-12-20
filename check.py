import json
from urllib.parse import urlparse
with open('packages.json') as file:
    rows = json.load(file)
assert len(rows) == len(set(r['name'] for r in rows)) >= 5
for row in rows:
    assert all(row.values())
    assert urlparse(row['source']).scheme == 'https'
    assert row['name'] in row['install']
    assert row['name'] in open('README.md').read()
