from django.urls import path
from Erode_Project.views.station_view import StationViewSet
from Erode_Project.views.daily_flow_view import StationDailyFlowAPIView

"""
URL Configuration: Hydrometric API Routes
Author: Michael Tamatey
Date: 2025-10-28

Purpose:
Defines REST API endpoints used by the frontend application to retrieve
hydrometric station information and associated daily flow datasets.
These routes support the interactive map and analytical chart components
in the Erode AI full-stack challenge.

Endpoints:
- /api/stations/
    Retrieves a filtered list of hydrometric stations with valid coordinates
    and available flow data for map visualization.

- /api/stations/<station_number>/daily-flows/
    Returns normalized daily discharge data for a selected station.
    Accepts optional `year` query parameter for temporal filtering.

Design Considerations:
- Uses DRF ViewSet for optimized list retrieval
- Separates flow retrieval into a dedicated APIView for clarity
- Compatible with multi-database routing for HYDAT data source
"""

urlpatterns = [
    path('stations/', StationViewSet.as_view({'get': 'list'}), name='station-list'),
    path('stations/<str:station_number>/daily-flows/', StationDailyFlowAPIView.as_view(), name='station-daily-flows'),
]