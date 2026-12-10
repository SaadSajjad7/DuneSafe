"""DuneSafe — composition root (dunesafe-server, ADR-02).

Builds the four components, wires the Observer listeners, starts the
escalation loop, and serves the two screens.

Run:  python app.py   then open  http://localhost:5000
"""
import threading

from flask import Flask

import config
from common.clock import Clock
from escalation_service.listeners import AuditListener, SmsNotifier
from escalation_service.log import EscalationLog
from escalation_service.service import EscalationService
from external_simulators.sim_sms_provider import SimSmsClient
from external_simulators.sim_weather_api import SimWeatherApiClient
from notification_adapter.gateway import SimSmsAdapter
from trip_service.api import make_trip_api
from trip_service.facade import TripApplicationFacade
from trip_service.monitor import TripMonitor
from trip_service.repository import TripRepository
from weather_adapter.adapter import SimWeatherAdapter
from web_dashboard.blueprint import make_dashboard
from web_portal.blueprint import make_web_portal


def build(db_path=config.DB_PATH, log_path="escalation.db"):
    clock = Clock()

    # Trip Service
    repo = TripRepository(db_path)
    facade = TripApplicationFacade(repo, clock)
    monitor = TripMonitor(repo, config.GRACE)

    # Outside systems (simulated) and the adapters around them
    sms_client = SimSmsClient()
    weather_client = SimWeatherApiClient()
    sms = SimSmsAdapter(sms_client)
    weather = SimWeatherAdapter(weather_client)

    # Escalation Service + its listeners (Observer wiring, once, at start-up)
    escalation = EscalationService(monitor, EscalationLog(log_path), weather, clock,
                                   config.INTERVAL, config.EXTREME_HEAT_C)
    audit = AuditListener()
    escalation.subscribe(SmsNotifier(sms))
    escalation.subscribe(audit)
    # A new recipient is one more line here, e.g. escalation.subscribe(InsurerNotifier(...))

    # Shared look (menu, styles) for the two screens
    app = Flask(__name__, template_folder="common/templates", static_folder="common/static")
    app.secret_key = config.SECRET_KEY
    app.register_blueprint(make_trip_api(facade, repo.all_ids))
    app.register_blueprint(make_web_portal(repo.regions))
    app.register_blueprint(make_dashboard(repo.region_names, sms_client, weather,
                                          weather_client, audit))
    return app, escalation


if __name__ == "__main__":
    app, escalation = build()
    stop = threading.Event()
    threading.Thread(target=escalation.run_forever,
                     args=(config.CHECK_EVERY_SECONDS, stop), daemon=True).start()
    print("DuneSafe running: open http://localhost:5000")
    app.run(host="0.0.0.0", port=5000, debug=False)
