#!/usr/bin/env python3
"""Rebuild frozen CSVs without network access; reject changed source transcriptions."""
import csv, hashlib, json
from pathlib import Path
P=Path(__file__).resolve().parents[1]
manifest=json.loads((P/'archive/manifest.json').read_text())
for name,expected in manifest.items():
    raw=(P/'archive'/name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==expected, f'Changed source transcription: {name}'
    (P/'data'/name).write_bytes(raw)
n=list(csv.DictReader((P/'data/nordhaus-light-prices.csv').open()))
f=list(csv.DictReader((P/'data/fouquet-pearson-uk-lighting.csv').open()))
for rows,count in [(n,25),(f,5)]:
    assert len(rows)==count
    assert len({r['year'] for r in rows})==count
    assert all(float(v)>0 for r in rows for v in r.values())
lookup={int(r['year']):r for r in n}
labour=lambda y:float(lookup[y]['labour_hours_per_1000_lumen_hours'])
print(json.dumps({
    'us_rows':len(n),'uk_rows':len(f),
    'labour_hours_1800':labour(1800),'labour_seconds_1992':labour(1992)*3600,
    'labour_minutes_1900':labour(1900)*60,'labour_seconds_1990':labour(1990)*3600,
    'labour_cost_fall_factor_1800_1992':labour(1800)/labour(1992),
    'uk_fuel_price_fall_factor':float(f[0]['fuel_price_2000_pence_per_kwh'])/float(f[-1]['fuel_price_2000_pence_per_kwh']),
    'uk_light_price_fall_factor':float(f[0]['light_price_2000_gbp_per_million_lumen_hours'])/float(f[-1]['light_price_2000_gbp_per_million_lumen_hours']),
    'uk_light_per_capita_growth_factor':float(f[-1]['light_consumption_million_lumen_hours_per_capita'])/float(f[0]['light_consumption_million_lumen_hours_per_capita'])
},indent=2))
