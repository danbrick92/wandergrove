from utils.base_handler import BaseHandler
from utils.download_handler import DownloadHandler
from globi_interactions.globi_interactions_transform_handler import GlobiInteractionsTransformHandler
from globi_interactions.globi_interaction_upload_handler import GlobiInteractionsUploadHandler


class GlobiInteractionsPipelineHandler(BaseHandler):
    async def run_handler(self) -> None:
        downloader = DownloadHandler(self.context)
        transformer = GlobiInteractionsTransformHandler(self.context)
        uploader = GlobiInteractionsUploadHandler(self.context)

        downloaded_files = await downloader.run_handler(
            downloader_fqcn="downloaders.stream_write_downloader.StreamWriteDownloader",
            raw_objects=self.config.globi_interactions.raw_objects,
            files_model_fqcn="globi_interactions.globi_interactions_models.GlobiInteractionsDownloadedFiles"
        )
        transformed_files = await transformer.run_handler(downloaded_files)
        await uploader.run_handler(transformed_files)
