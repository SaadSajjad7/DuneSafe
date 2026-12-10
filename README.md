# DuneSafe

**BCS 305 Software Architecture · Fall 2026**
Saad Sajjad (20230003905) · Syed Talha (20230004079)

DuneSafe is a safety net for desert trips in the UAE. A trip leader registers the trip before leaving. If the group does not check out on time, DuneSafe automatically alerts the group, then the emergency contact, then the rescue authority.

## How to run

You need Python 3.10 or newer.

```
pip install -r requirements.txt
python app.py
```

Open **http://localhost:5000** in your browser.

To run the tests:

```
python -m pytest
```

## How to use it

1. **Sign in** – create a trip leader account.
2. **Register a trip** – enter the route, vehicle, return time, members and emergency contact.
3. **My trip** – start the trip, send check-ins, and check out when you are back.
4. **Rescue dashboard** – see overdue and escalated trips and resolve them.

For the demo, times are shortened: a trip becomes overdue 30 seconds after its return time, and each escalation step follows 15 seconds later. SMS and weather are simulated and shown on the dashboard.

## Folder structure

Each folder is one component from the architecture.

| Folder | Component |
| --- | --- |
| `web_portal/` | Web Portal – trip leader pages and offline queue |
| `web_dashboard/` | Web Dashboard – rescue officer pages |
| `trip_service/` | Trip Service – trip rules, accounts and database |
| `escalation_service/` | Escalation Service – detects overdue trips and escalates |
| `notification_adapter/` | Notification Adapter – connects to the SMS provider |
| `weather_adapter/` | Weather Adapter – connects to the weather service |
| `external_simulators/` | Simulated SMS provider and weather API |
| `tests/` | Automated tests |
| `docs/` | UML diagram set (PDF) and draw.io diagram files |
