# DriveGuard AI - Technical Documentation

## 1. Project Overview

DriveGuard AI is an academic driver monitoring prototype
that uses computer vision to detect drowsiness and yawning.

## 2. Main Features

- Real-time webcam monitoring.
- CNN-based eye state classification.
- EAR-based eye closure detection.
- MAR-based yawning detection.
- Personalized driver profiles.
- EAR calibration.
- Alert history and statistics.
- Monitoring session management.
- Evidence image management.
- GPS and OpenStreetMap integration.
- CSV data export.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Deep Learning | TensorFlow, Keras, CNN V3 |
| Computer Vision | OpenCV, MediaPipe |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Mapping | Leaflet, OpenStreetMap |
| Testing | Python unittest |
| Version Control | Git, GitHub |

## 4. Windows Installation

Recommended environment: Python 3.11 (64-bit).

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements_windows.txt
pip check
```

## 5. Running the Application

```powershell
python app.py
```

Open http://127.0.0.1:5000 in a web browser.

Press Ctrl+C in the terminal to stop the server.

## 6. System Architecture

```mermaid
flowchart TD
    A[Webcam] --> B[OpenCV]
    B --> C[MediaPipe FaceMesh]
    B --> D[CNN V3]
    C --> E[EAR and MAR]
    D --> F[Detection Logic]
    E --> F
    F --> G[Alert Management]
    G --> H[SQLite]
    G --> I[Flask Backend]
    H --> I
    I --> J[Web Dashboard]
    K[Browser GPS] --> I
    J --> L[Leaflet Map]
```

## 7. Core Modules

| File | Responsibility |
|---|---|
| app.py | Flask application and API routes |
| camera_stream.py | Camera and detection pipeline |
| database.py | SQLite data storage |
| driveguard_features.py | Profiles, calibration and sessions |
| driveguard_gps.py | GPS integration |
| driveguard_evidence_delete.py | Evidence deletion |
| templates/index.html | Main dashboard |
| static/js/gps.js | GPS map interaction |
| tests/test_database.py | Database unit tests |

## 8. API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Main dashboard |
| GET | /video_feed | Camera video stream |
| GET | /api/status | Current monitoring status |
| GET | /api/status/stream | Real-time status stream |
| GET | /api/statistics | Alert statistics |
| GET | /api/history | Alert history |
| GET | /api/export/csv | CSV export |
| POST | /api/camera/stop | Stop camera |

## 9. Detection Parameters

| Parameter | Default value |
|---|---:|
| EAR threshold | 0.21 |
| MAR threshold | 0.50 |
| CNN threshold | 0.052847 |
| Drowsiness duration | 2 seconds |
| Yawning duration | 1.5 seconds |

EAR and MAR thresholds may vary according to
the active driver profile and calibration.

## 10. Performance

The system uses paginated alert history and
Server-Sent Events for real-time monitoring.

Database indexes and refresh request controls
can reduce unnecessary processing overhead.

Actual performance depends on hardware,
camera resolution and workload.

## 11. Automated Testing

Run database unit tests:

```powershell
python -m unittest discover -s tests -v
```

The tests use temporary SQLite databases.

Database tests do not measure CNN accuracy,
real-world detection reliability or driving safety.

## 12. Troubleshooting

### Camera unavailable

Check camera permissions and close applications
that are already using the webcam.

### GPS map unavailable

Check Internet connectivity and DNS resolution.
Use the Reload map button if available.

### Python dependency errors

Activate the virtual environment and run:

```powershell
python -m pip check
```

Use requirements_windows.txt on Windows.

## 13. Privacy and Security

- Do not publish personal evidence images.
- Do not publish personal GPS coordinates.
- Do not commit local databases.
- Keep virtual environments outside version control.
- Obtain consent before collecting personal images.
- Review staged files before pushing to GitHub.
- Run the prototype locally unless suitable access
  controls have been implemented.

## 14. Project Limitations

DriveGuard AI is an academic prototype, not a
certified automotive safety system.

Detection quality may vary with lighting,
camera quality, glasses and face visibility.

Test the system while stationary.
Do not rely on this prototype for driving safety.

## 15. Development Workflow

1. Work on a dedicated Git branch.
2. Implement a focused change.
3. Review the source code.
4. Run automated and manual tests.
5. Commit and push the changes.
6. Submit a pull request for team review.

Do not merge into main without team approval.
