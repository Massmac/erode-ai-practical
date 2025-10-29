from django.db import models


"""
Models: Station, DailyFlow
Author: Michael Tamatey
Date: 2025-10-28

Purpose:
Defines Django ORM mappings to the official HYDAT hydrometric database schema,
distributed by Environment and Climate Change Canada. These models provide
structured access to hydrometric station metadata and monthly-recorded flow
measurements used for time-series reconstruction.

Important:
HYDAT is an externally maintained database. These models are declared with 
managed = False to prevent Django from applying migrations or modifying schema.

Context:
Models support backend API endpoints that power the Erode AI hydrometric viewer
challenge. They allow selection, mapping, and analysis of water resource data
across Canada.

-------------------------------------------------------------------------------
Station Model
-------------------------------------------------------------------------------
- Represents hydrometric station metadata including:
    • Geographic location
    • Basin characteristics
    • Operational program status
    • Agency and datum references

- Used primarily to:
    • Display clickable station markers on the map
    • Provide descriptive information in the UI details panel
"""
class Station(models.Model):
    station_number = models.CharField(max_length=7, primary_key=True)  # STATION_NUMBER
    station_name = models.CharField(max_length=80)  # STATION_NAME
    province = models.CharField(max_length=2, db_column='PROV_TERR_STATE_LOC')

    regional_office_id = models.CharField(max_length=1, null=True)
    hyd_status = models.CharField(max_length=1, null=True, db_column='HYD_STATUS')
    sed_status = models.CharField(max_length=1, null=True, db_column='SED_STATUS')

    latitude = models.FloatField(null=True)
    longitude = models.FloatField(null=True)

    drainage_gross = models.FloatField(null=True, db_column='DRAINAGE_AREA_GROSS')
    drainage_effective = models.FloatField(null=True, db_column='DRAINAGE_AREA_EFFECT')

    rhbn = models.BooleanField(null=True)
    real_time = models.BooleanField(null=True, db_column='REAL_TIME')

    contributor_id = models.IntegerField(null=True)
    operator_id = models.IntegerField(null=True)
    datum_id = models.IntegerField(null=True)

    class Meta:
        managed = False
        db_table = 'STATIONS'
        app_label = 'Erode_Project'


"""
-------------------------------------------------------------------------------
DailyFlow Model
-------------------------------------------------------------------------------
- Represents hydrometric discharge values from the HYDAT DLY_FLOWS table.
- Data is provided in monthly rows with columns FLOW1..FLOW31 that require
  reconstruction into a normalized daily format before visualization.

- Used primarily to:
    • Feed the flow chart and annual summary metrics
    • Support dynamic data exploration per station and year

Notes:
Primary key use is constrained by HYDAT schema. Although STATION_NUMBER is 
unique per year-month combination logically, HYDAT stores each month as a row.
"""

class DailyFlow(models.Model):
    station_number = models.CharField(max_length=7, db_column='STATION_NUMBER', primary_key=True)
    year = models.IntegerField(db_column='YEAR')
    month = models.IntegerField(db_column='MONTH')
    flow1 = models.FloatField(db_column='FLOW1', null=True)
    flow2 = models.FloatField(db_column='FLOW2', null=True)
    flow3 = models.FloatField(db_column='FLOW3', null=True)
    flow4 = models.FloatField(db_column='FLOW4', null=True)
    flow5 = models.FloatField(db_column='FLOW5', null=True)
    flow6 = models.FloatField(db_column='FLOW6', null=True)
    flow7 = models.FloatField(db_column='FLOW7', null=True)
    flow8 = models.FloatField(db_column='FLOW8', null=True)
    flow9 = models.FloatField(db_column='FLOW9', null=True)
    flow10 = models.FloatField(db_column='FLOW10', null=True)
    flow11 = models.FloatField(db_column='FLOW11', null=True)
    flow12 = models.FloatField(db_column='FLOW12', null=True)
    flow13 = models.FloatField(db_column='FLOW13', null=True)
    flow14 = models.FloatField(db_column='FLOW14', null=True)
    flow15 = models.FloatField(db_column='FLOW15', null=True)
    flow16 = models.FloatField(db_column='FLOW16', null=True)
    flow17 = models.FloatField(db_column='FLOW17', null=True)
    flow18 = models.FloatField(db_column='FLOW18', null=True)
    flow19 = models.FloatField(db_column='FLOW19', null=True)
    flow20 = models.FloatField(db_column='FLOW20', null=True)
    flow21 = models.FloatField(db_column='FLOW21', null=True)
    flow22 = models.FloatField(db_column='FLOW22', null=True)
    flow23 = models.FloatField(db_column='FLOW23', null=True)
    flow24 = models.FloatField(db_column='FLOW24', null=True)
    flow25 = models.FloatField(db_column='FLOW25', null=True)
    flow26 = models.FloatField(db_column='FLOW26', null=True)
    flow27 = models.FloatField(db_column='FLOW27', null=True)
    flow28 = models.FloatField(db_column='FLOW28', null=True)
    flow29 = models.FloatField(db_column='FLOW29', null=True)
    flow30 = models.FloatField(db_column='FLOW30', null=True)
    flow31 = models.FloatField(db_column='FLOW31', null=True)

    class Meta:
        managed = False
        db_table = 'DLY_FLOWS'
        app_label = 'Erode_Project'