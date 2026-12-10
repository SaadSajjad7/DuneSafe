"""Entry point for hosting (Render, or any server that runs gunicorn).

gunicorn imports `app` from here. The escalation loop is started once, in
this process — so the server must run exactly ONE worker process (see
render.yaml), otherwise each worker would run its own escalation loop.
"""
import threading

import config
from app import build

app, escalation = build()
_stop = threading.Event()
threading.Thread(target=escalation.run_forever,
                 args=(config.CHECK_EVERY_SECONDS, _stop), daemon=True).start()
