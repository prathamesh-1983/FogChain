# FogChain — Real-Time Railway Delay Propagation & Connection Protection Engine

A deterministic, event-driven railway disruption prototype for the AWS Winter Hacks **Fog Mode** theme.

> **Important data disclaimer:** All stations, train services, schedules, passenger cohorts and events included here are synthetic demonstration data. This app does not connect to Indian Railways and must not be used to make real travel decisions.

## Features
- Real-time dashboard and network health indicator.
- Illustrative railway topology map.
- Deterministic connection-buffer and missed-connection analysis.
- Manual delay event injection.
- Automatic delay simulation every 12 seconds when enabled.
- WebSocket push updates to Chrome.
- Alternative route search over a sample station graph.
- Event history and reset controls.
- FastAPI backend and responsive frontend.

## Requirements
- Windows 10/11, macOS or Linux
- Python 3.11+
- VS Code (recommended)
- Google Chrome

## Run on Windows / VS Code
1. Install Python 3.11 or newer from https://www.python.org/downloads/. On Windows, tick **Add Python to PATH**.
2. Extract `FogChain_Project.zip`.
3. Open the extracted `fogchain` folder in VS Code (File → Open Folder).
4. Open Terminal → New Terminal.
5. Create a virtual environment:
   ```powershell
   py -m venv .venv
   ```
6. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, select Command Prompt in the VS Code terminal and run:
   ```cmd
   .venv\Scripts\activate.bat
   ```
7. Install packages:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
8. Start the server:
   ```powershell
   python -m uvicorn app.main:app --reload
   ```
9. Open Chrome and visit **http://127.0.0.1:8000**.
10. Keep the terminal running while using the app. Press `Ctrl + C` to stop the server.

API documentation: **http://127.0.0.1:8000/docs**  
Health check: **http://127.0.0.1:8000/api/health**

## Demo walkthrough
1. Open Overview and note the initial train status.
2. Go to Disruption simulator.
3. Select `FC101` and inject a 25-minute delay.
4. Open Connection protection to see the changed connection buffer and risk.
5. Open Event stream to inspect the generated event.
6. Open Route planner and calculate a sample route.
7. Start automatic simulation to see WebSocket updates.
8. Reset the network before recording a clean demo.

## Test
With the virtual environment activated:
```powershell
pytest -q
```

## API
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Health check |
| GET | `/api/state` | Dashboard snapshot |
| POST | `/api/delay` | Inject delay |
| POST | `/api/simulation/start` | Start simulator |
| POST | `/api/simulation/stop` | Pause simulator |
| POST | `/api/reset` | Reset synthetic network |
| POST | `/api/routes` | Search sample graph |
| WS | `/ws` | Live state updates |

## Project structure
```text
fogchain/
├── app/
│   ├── __init__.py
│   ├── data.py
│   ├── engine.py
│   └── main.py
├── static/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── tests/
│   └── test_engine.py
├── .gitignore
├── Dockerfile
├── README.md
└── requirements.txt
```

## AWS deployment direction
The included version is a local FastAPI prototype. A future AWS deployment can use:
- Static frontend: AWS Amplify or S3 + CloudFront.
- API: API Gateway + Lambda.
- Persistent train/event state: DynamoDB.
- Scheduled ingestion and event routing: EventBridge.
- Notifications: SNS.
- Logs and metrics: CloudWatch.

The local app currently uses in-memory state and a FastAPI WebSocket endpoint. It is not yet an AWS-deployed system. A production implementation needs persistent storage, AWS-compatible real-time delivery, an authorised railway data source, and stronger railway timetable/transfer validation. Never commit cloud credentials to GitHub.

## Known limitations
- Synthetic data only; no official live train feed.
- In-memory state resets when the backend restarts.
- Route search uses illustrative graph edge times, not live departures, actual timetables, ticket availability or seat inventory.
- The connection engine demonstrates schedule-buffer arithmetic; it is not railway dispatch logic.
- Add a suitable open-source license before public reuse.
