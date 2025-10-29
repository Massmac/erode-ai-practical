# Hydrometric Data Viewer (Erode AI Challenge)
Author: Michael Tamatey
Date: October 28, 2025
# Overview

This project is a mini full-stack application built for the Erode AI Full-Stack Developer Challenge.

The application loads Canadian hydrometric stations and their associated daily flow measurements from the official Environment and Climate Change Canada HYDAT database. Users can:

- View stations on an interactive map
- Select a station to view metadata
- Explore daily flow time-series charts
- View annual flow summary statistics
- Filter stations by province

# Tech Stack & Justification
Layer Technology Reason
- Frontend, React + Vite + TailwindCSS Fast development, modern UI, highly responsive
- Map, Leaflet (via react-leaflet) Lightweight GIS support for spatial visualization
- Charts, Recharts Clean, interactive data visualization
- Backend, Django REST Framework Robust API layer with multi-DB support
- Database, HYDAT SQLite Official hydrometric dataset from ECCC

# Architecture
Frontend (React)
│
── Calls Django REST API
        │
        ── Reads HYDAT SQLite (via DB router - read-only)

# Key API Endpoints
- GET	/api/stations/	List stations with valid flow + coordinates
- GET	/api/stations/<station>/daily-flows/?year=YYYY	Daily flow dataset for selected station

# Running the Project
Prerequisites

- Python 3.11.9
- Node.js 18+
- HYDAT SQLite file downloaded and placed in Django project root

# Backend Setup (Django)
- Download the HYDAT SQLite database from: https://collaboration.cmc.ec.gc.ca/cmc/hydrometrics/www/Hydat_sqlite3_20251014.zip
- Open ErodeProject
- Extract the file `hydat.sqlite` and place it in: ErodeProject
- python -m venv .venv
- source .venv/bin/activate  # Windows: .venv\Scripts\activate
- pip install -r requirements.txt
- python manage.py runserver


Backend runs at:

http://127.0.0.1:8000/

# Frontend Setup (React)
- Open Erode-Frontend
- npm install
- npm run dev

Frontend runs at:

http://localhost:5173/

# Features Demonstrated
Feature	Status
- Display hydrometric stations on map
- Station details panel
- Daily flow chart
- Filtering by province
- Annual flow summary (max/min/mean)
- Subset data loading for performance

# Assumptions & Simplifications
- Only a subset of 200 stations returned to improve performance
- Focused on daily flow dataset
- HYDAT remains read-only via Django DB routing for safety

# Conclusion

This solution demonstrates the ability to:

- Work across backend + database + frontend + data viz
- Transform raw climate data into intuitive insights
- Deliver a clean and maintainable codebase
- Solve real problems in renewable forecasting and hydrology

# Thank You.
