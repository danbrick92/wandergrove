from utils.base_handler import BaseHandler
from sinas.sinas_download_handler import SinasDownloadHandler
from sinas.sinas_transform_handler import SinasTransformHandler
from sinas.sinas_upload_handler import SinasUploadHandler


class SinasPipelineHandler(BaseHandler):
    async def run_handler(self) -> None:
        self.config.sinas.raw_objects = self._get_raw_objects_to_download(self.config.sinas.raw_objects)
        self._exit_if_nothing_to_download(self.config.sinas.raw_objects)

        downloader = SinasDownloadHandler(self.context)
        transformer = SinasTransformHandler(self.context)
        uploader = SinasUploadHandler(self.context)

        downloaded_files = await downloader.run_handler()
        exit()
        transformed_files = await transformer.run_handler(downloaded_files)
        await uploader.run_handler(transformed_files)
