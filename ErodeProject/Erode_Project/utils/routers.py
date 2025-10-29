"""
Database Router: HydatRouter
Author: Michael Tamatey
Date: 2025-10-28

Purpose:
Directs Django ORM operations for the HYDAT reference database used in this project.
Since the HYDAT database is managed externally by Environment and Climate Change Canada,
it must not be modified through Django migrations. This router ensures read-only access
to the correct SQLite connection and protects the integrity of imported hydrometric tables.

Responsibilities:
- Route read and write operations for models within the Erode_Project app to the
  'hydat' database connection
- Prevent Django from attempting to migrate (create or alter) tables in HYDAT
- Support seamless multi-database configuration within Django

Behavior Summary:
- db_for_read():    Reads hydrometric model data exclusively from hydat DB
- db_for_write():   Writes are also routed to hydat (though migrations are blocked)
- allow_migrate():  Always returns False to prevent schema modifications

Context:
This configuration is critical for safely integrating HYDAT’s official water
resource records into the Erode AI hydrometric data viewer challenge.
"""

class HydatRouter:
    app_label = 'Erode_Project'

    def db_for_read(self, model, **hints):
        if model._meta.app_label == self.app_label:
            return 'hydat'
        return None

    def db_for_write(self, model, **hints):
        if model._meta.app_label == self.app_label:
            return 'hydat'
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == self.app_label:
            return False
        return None