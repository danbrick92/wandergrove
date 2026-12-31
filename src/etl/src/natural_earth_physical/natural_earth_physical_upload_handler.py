import pyogrio  # type: ignore

from utils.base_handler import BaseHandler
from natural_earth_physical.natural_earth_physical_models import NaturalEarthPhysicalTransformedFiles


class NaturalEarthPhysicalUploadHandler(BaseHandler):
    @staticmethod
    def _quote_connection_value(value: str) -> str:
        return value.replace("\\", "\\\\").replace("'", "\\'")

    def _get_connection_string(self) -> str:
        db = self.config.db
        return "PG:" + " ".join(
            f"{key}='{self._quote_connection_value(value)}'"
            for key, value in (
                ("dbname", db.database),
                ("host", db.host),
                ("port", str(db.port)),
                ("user", db.user),
                ("password", db.password.get_secret_value()),
            )
        )

    async def run_handler(self, params: NaturalEarthPhysicalTransformedFiles) -> None:
        schema = self.config.natural_earth_physical.sql_schema

        self.log(f"Uploading: {len(params.shapefile_paths)} shapefiles to {schema}; each as separate tables")
        for shp in params.shapefile_paths:
            table = shp.stem

            self.log(f"Uploading {shp.name} to {schema}.{table}")
            dataframe = pyogrio.read_dataframe(shp)
            pyogrio.write_dataframe(
                dataframe,
                path=self._get_connection_string(),
                layer=table,
                driver="PostgreSQL",
                layer_options={"SCHEMA": schema, "OVERWRITE": "YES"},
            )

        self.log(f"Completed upload of {len(params.shapefile_paths)} shapefiles to Postgres")
