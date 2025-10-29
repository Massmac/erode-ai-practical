from rest_framework import serializers
import datetime

"""
Serializer: DailyFlowSerializer
Author: Michael Tamatey
Date: 2025-10-28

Purpose:
Transforms backend hydrometric daily flow data into a clean and
well-formatted API response. Primarily used by the StationDailyFlowAPIView
to provide frontend components with dataset values ready for chart
visualization and statistical analysis.

Responsibilities:
- Format Python date objects to ISO string output for user-friendly display
- Round flow values to two decimal places for readability
- Support transformation of manually expanded monthly → daily flow data
  from HYDAT DLY_FLOWS table

Fields:
- date: Hydrological observation date
- flow: Rounded discharge value (m³/s)

Context:
Part of the Erode AI full-stack challenge backend layer,
enabling accurate visualization and analytics in the frontend.
"""

class DailyFlowSerializer(serializers.Serializer):
    date = serializers.DateField()
    flow = serializers.SerializerMethodField()

    def get_flow(self, obj):
        return round(obj["flow"], 2)