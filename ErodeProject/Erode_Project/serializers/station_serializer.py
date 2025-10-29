from rest_framework import serializers
from Erode_Project.models import Station

"""
Serializer: StationSerializer
Author: Michael Tamatey
Date: 2025-10-28

Purpose:
Converts hydrometric station model data into a JSON serializable format 
for map visualization and metadata display in the frontend application.
Ensures that only relevant public-facing fields are exposed from the 
HYDAT station records.

Responsibilities:
- Serialize essential station identification and physical attributes
- Support frontend mapping by providing coordinates in usable format
- Provide metadata context such as drainage basin and program status

Fields Provided:
- station_number: Unique 7-character identifier for each HYDAT station
- station_name: Official name of the hydrometric station
- province: Geographic region of station location
- latitude, longitude: Coordinates for map plot placement
- drainage_gross, drainage_effective: Basin area contributing flow
- hyd_status: Hydrometric program state (Active/Discontinued)
- sed_status: Sediment program state (Active/Discontinued)
- real_time: Whether the station supports real-time reporting

Context:
Used by the StationViewSet to populate clickable map markers in the
Hydrometric Data Viewer dashboard for Erode AI’s full-stack challenge.
"""

class StationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Station
        fields = [
            'station_number',
            'station_name',
            'province',
            'latitude',
            'longitude',
            'drainage_gross',
            'drainage_effective',
            'hyd_status',
            'sed_status',
            'real_time',
        ]