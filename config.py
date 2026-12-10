"""Timings for DuneSafe.

The real system uses the values from the requirements (FR-08, FR-10, FR-12).
DEMO mode compresses minutes into seconds so a full escalation can be shown
live in about two minutes.
"""
from datetime import timedelta

DEMO = True

if DEMO:
    GRACE = timedelta(seconds=30)           # real: 30 minutes  (FR-08)
    INTERVAL = timedelta(seconds=15)        # real: 15 minutes  (FR-10)
    CHECK_EVERY_SECONDS = 2                 # real: 10 seconds  (ADR-01)
else:
    GRACE = timedelta(minutes=30)
    INTERVAL = timedelta(minutes=15)
    CHECK_EVERY_SECONDS = 10

EXTREME_HEAT_C = 45.0                       # FR-12: intervals halve above this
DB_PATH = "dunesafe.db"

# Signs the session cookie that keeps a trip leader signed in (UC11).
# Kept in a file so every worker process and every restart uses the same key.
import os as _os
_KEY_FILE = "secret.key"
if not _os.path.exists(_KEY_FILE):
    with open(_KEY_FILE, "w") as _f:
        _f.write(_os.urandom(32).hex())
SECRET_KEY = open(_KEY_FILE).read().strip()
