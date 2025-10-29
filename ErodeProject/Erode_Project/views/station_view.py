from rest_framework import viewsets
from django.db.models import Exists, OuterRef
from Erode_Project.models import Station, DailyFlow
from Erode_Project.serializers.station_serializer import StationSerializer

"""
ViewSet: StationViewSet
Author: Michael Tamatey
Date: 2025-10-28

Purpose:
Exposes a read-only API endpoint that provides a filtered list of hydrometric
stations for frontend map visualization. This ensures only relevant and
plottable stations are returned to improve application usability and performance.

Responsibilities:
- Query the HYDAT Station table using read-only external database connection
- Annotate each station with a boolean indicating if valid flow data exists
- Filter out stations lacking flow records and those without geographic coordinates
- Limit results to the first 200 entries to maintain map responsiveness
- Serialize data for clean JSON output to the frontend

Filtering Behavior:
- has_flow: Uses a database-level EXISTS subquery to ensure station has at least one
            corresponding DailyFlow entry (performance-optimized)
- latitude/longitude: Ensures valid mapping coordinates

Context:
This endpoint backs the map UI in the hydrometric dashboard for the Erode AI
full-stack challenge. It ensures that only selectable stations display on the map,
improving user interaction, clarity, and application speed.

Output:
List of station objects formatted via StationSerializer for React consumption.
"""

class StationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Station.objects.using('hydat').annotate(
        has_flow=Exists(
            DailyFlow.objects.using('hydat').filter(
                station_number=OuterRef('station_number')
            )
        )
    ).filter(
        has_flow=True,
        latitude__isnull=False,
        longitude__isnull=False
    )[:200]

    serializer_class = StationSerializer