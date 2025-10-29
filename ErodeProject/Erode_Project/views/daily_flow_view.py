from rest_framework.response import Response
from rest_framework.views import APIView
from Erode_Project.models import DailyFlow
from Erode_Project.serializers.daily_flow_serializer import DailyFlowSerializer
import datetime

"""
API View: StationDailyFlowAPIView
Author: Michael Tamatey
Date: 2025-10-28

Purpose:
Returns daily hydrometric flow data for a selected station and optional year.
This endpoint transforms monthly-recorded HYDAT data (spread across FLOW1..FLOW31
fields within each monthly record) into a normalized daily dataset for
visualization on the frontend.

Responsibilities:
- Accepts station_number via URL and optional 'year' query parameter
- Queries HYDAT DLY_FLOWS SQLite table using the database router
- Iterates monthly flow columns and constructs valid date objects
- Excludes null flows and invalid dates (e.g., February 30)
- Serializes data into a clean time-series format (date, flow)

Query Parameters:
- year (optional): Restricts results to values from a specific year

Response Format:
[
    {
        "date": "1976-01-01",
        "flow": 34.25
    },
    ...
]

Context:
Used by the React Chart component to display flow behavior and annual summaries
within the Erode AI hydrometric visualization challenge. Supports dynamic data
loading based on user interaction on the map interface.
"""

class StationDailyFlowAPIView(APIView):
    def get(self, request, station_number):
        year = request.GET.get('year')
        qs = DailyFlow.objects.using('hydat').filter(station_number=station_number)

        if year:
            qs = qs.filter(year=year)

        daily_entries = []

        for row in qs:
            days_in_month = 31 
            for day in range(1, days_in_month + 1):
                flow_value = getattr(row, f"flow{day}", None)
                if flow_value is not None:
                    try:
                        date = datetime.date(row.year, row.month, day)
                        daily_entries.append({"date": date, "flow": flow_value})
                    except ValueError:
                        pass  
                        
        serializer = DailyFlowSerializer(daily_entries, many=True)
        return Response(serializer.data)