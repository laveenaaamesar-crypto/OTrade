import sys
from datetime import datetime
sys.path.insert(0, r'd:\Office all work\treading\treading_site')
from treading_mainapp.notification import get_trayodashi_effective_dates

print(get_trayodashi_effective_dates(datetime(2026, 7, 12, 0, 0)))
print(get_trayodashi_effective_dates(datetime(2026, 7, 26, 0, 0)))
print(get_trayodashi_effective_dates(datetime(2026, 7, 10, 0, 0)))
