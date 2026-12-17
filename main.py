

import json
import os
import re

for other in os.listdir("/input"):
    rows = []
    row = []
    for number, line, an in re.findall(r'(?:[ \t]*"((?:[^"]|"")*)"[ \t\r]*|([^,\n]*))(,|\n|$)', open("/input/" + other, newline="").read()):
        row.append((number or line.strip()).replace('""', '"') or None)
        if an != ",":
            if any(row):
                rows.append(row)
            row = []
    json.dump([dict(zip(rows[0], row + [None] * len(rows[0]))) for row in rows[1:]], open("/output/" + other[:-3] + ".out", "w"))