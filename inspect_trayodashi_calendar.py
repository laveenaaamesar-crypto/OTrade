import os, sys
from datetime import datetime
sys.path.insert(0, r'd:\Office all work\treading\treading_site')
os.chdir(r'd:\Office all work\treading\treading_site')
from treading_mainapp.views import build_calendar_events

events = build_calendar_events()
tray = [e for e in events if e['extendedProps'].get('eventType') == 'trayodashi']
print('Total trayodashi events:', len(tray))
for e in tray:
    start = e.get('start')
    display = e['extendedProps'].get('displayDate')
    label = e['extendedProps'].get('label')
    print(start, display, label)

# show only July 2026
print('\nJuly 2026 trayodashi entries:')
for e in tray:
    start = e.get('start')
    if isinstance(start, str) and start.startswith('2026-07'):
        print(start, e['extendedProps'].get('displayDate'), e['extendedProps'].get('label'))
    elif hasattr(start, 'startswith'):
        print(start)
