import sys, csv, os
from datetime import datetime
sys.path.insert(0, r'd:\Office all work\treading\treading_site')
from treading_mainapp.notification import get_trayodashi_effective_dates

csv_path = os.path.join(r'd:\Office all work\treading\treading_site', 'treading_mainapp', 'data', 'trayodashi.csv')

with open(csv_path, newline='', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    for row in reader:
        start = row.get('start','').strip()
        if not start:
            continue
        if start.startswith('2026-07'):
            try:
                parsed = datetime.strptime(start, '%Y-%m-%d %H:%M')
            except ValueError:
                try:
                    parsed = datetime.strptime(start, '%Y-%m-%d')
                except ValueError:
                    parsed = None
            eff = get_trayodashi_effective_dates(parsed)
            print('raw:', start, '->', eff)
