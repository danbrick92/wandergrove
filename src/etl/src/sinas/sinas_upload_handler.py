from utils.base_handler import BaseHandler
from sinas.sinas_models import SinasTransformedFiles, SinasModel


class SinasUploadHandler(BaseHandler):
    async def run_handler(self, params: SinasTransformedFiles) -> None:
        table = self.config.sinas.sql_table_name
        self.log(f"Uploading: {len(params.sinas_main_csv)} rows to {table}")
        
        rename_map = {
            name: field.alias
            for name, field in SinasModel.model_fields.items()
            if field.alias
        }

        df = params.sinas_main_csv.rename(rename_map, strict=False)
        df.write_database(
            table_name=self.config.sinas.sql_table_name,
            connection=self.config.db.url,
            if_table_exists="append",
            engine="adbc"
        )
        self.log(f"Completed upload of {len(params.sinas_main_csv)} rows to {table}")
