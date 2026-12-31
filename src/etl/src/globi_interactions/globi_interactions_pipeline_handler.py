from typing import cast
from utils.base_handler import BaseHandler
from utils.download_handler import DownloadHandler
from transformer_handlers.single_dataframe_transform_handler import SingleDataframeTransformHandler

from globi_interactions.globi_interactions_models import GlobiInteractionsTransformedFiles
from globi_interactions.globi_interaction_upload_handler import GlobiInteractionsUploadHandler


class GlobiInteractionsPipelineHandler(BaseHandler):
    async def run_handler(self) -> None:
        downloader = DownloadHandler(self.context)
        transformer = SingleDataframeTransformHandler(self.context)
        uploader = GlobiInteractionsUploadHandler(self.context)

        downloaded_files = await downloader.run_handler(
            downloader_fqcn="downloaders.zenodo_downloader.ZenodoDownloader",
            raw_objects=self.config.globi_interactions.raw_objects,
            files_model_fqcn="globi_interactions.globi_interactions_models.GlobiInteractionsDownloadedFiles",
        )
        transformed_files_raw = await transformer.run_handler(
            params=downloaded_files,
            dataframe_model_fqcn="globi_interactions.globi_interactions_models.GlobiInteractionsModel",
            filename=list(self.config.globi_interactions.raw_objects.keys())[0],
            separator="\t",
            transformed_model_fqcn="globi_interactions.globi_interactions_models.GlobiInteractionsTransformedFiles",
        )
        transformed_files = cast(GlobiInteractionsTransformedFiles, transformed_files_raw)
        await uploader.run_handler(transformed_files)
