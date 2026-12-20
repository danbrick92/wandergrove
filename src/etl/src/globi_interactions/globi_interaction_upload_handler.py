from utils.base_handler import BaseHandler
from globi_interactions.globi_interactions_models import GlobiInteractionsTransformedFiles, GlobiInteractionsModel


class GlobiInteractionsUploadHandler(BaseHandler):
    async def run_handler(self, params: GlobiInteractionsTransformedFiles) -> None:
        table = self.config.globi_interactions.sql_table_name
        self.log(f"Uploading: {len(params.globi_interactions_tsv_gz)} rows to {table}")
        exit()
        
        rename_map = {
            name: field.alias
            for name, field in GlobiInteractionsModel.model_fields.items()
            if field.alias
        }

        df = params.globi_interactions_tsv_gz.rename(rename_map, strict=False)
        df.write_database(
            table_name=self.config.globi_interactions.sql_table_name,
            connection=self.config.db.url,
            if_table_exists="append",
            engine="adbc"
        )
        self.log(f"Completed upload of {len(params.globi_interactions_tsv_gz)} rows to {table}")
