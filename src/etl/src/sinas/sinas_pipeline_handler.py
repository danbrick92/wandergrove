from utils.base_handler import BaseHandler
from utils.download_handler import DownloadHandler
from sinas.sinas_transform_handler import SinasTransformHandler
from sinas.sinas_upload_handler import SinasUploadHandler


class SinasPipelineHandler(BaseHandler):
    async def run_handler(self) -> None:
        downloader = DownloadHandler(self.context)
        transformer = SinasTransformHandler(self.context)
        uploader = SinasUploadHandler(self.context)

        downloaded_files = await downloader.run_handler(
            downloader_fqcn="downloaders.zenodo_downloader.ZenodoDownloader",
            raw_objects=self.config.sinas.raw_objects,
            files_model_fqcn="sinas.sinas_models.SinasDownloadedFiles"
        )
        exit()
        transformed_files = await transformer.run_handler(downloaded_files)
        await uploader.run_handler(transformed_files)
