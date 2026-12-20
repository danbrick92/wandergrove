from utils.base_handler import BaseHandler
from globi_interactions.globi_interactions_download_handler import GlobiDownloadHandler
from globi_interactions.globi_interactions_transform_handler import GlobiInteractionsTransformHandler
from globi_interactions.globi_interaction_upload_handler import GlobiInteractionsUploadHandler


class GlobiInteractionsPipelineHandler(BaseHandler):
    async def run_handler(self) -> None:
        downloader = GlobiDownloadHandler(self.context)
        transformer = GlobiInteractionsTransformHandler(self.context)
        uploader = GlobiInteractionsUploadHandler(self.context)

        downloaded_files = await downloader.run_handler()
        transformed_files = await transformer.run_handler(downloaded_files)
        await uploader.run_handler(transformed_files)
