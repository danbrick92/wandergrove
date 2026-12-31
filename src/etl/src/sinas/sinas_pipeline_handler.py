from typing import cast
from utils.base_handler import BaseHandler
from utils.download_handler import DownloadHandler
from transformer_handlers.single_dataframe_transform_handler import SingleDataframeTransformHandler
from sinas.sinas_upload_handler import SinasUploadHandler
from sinas.sinas_models import SinasTransformedFiles


class SinasPipelineHandler(BaseHandler):
    async def run_handler(self) -> None:
        downloader = DownloadHandler(self.context)
        transformer = SingleDataframeTransformHandler(self.context)
        uploader = SinasUploadHandler(self.context)

        downloaded_files = await downloader.run_handler(
            downloader_fqcn="downloaders.zenodo_downloader.ZenodoDownloader",
            raw_objects=self.config.sinas.raw_objects,
            files_model_fqcn="sinas.sinas_models.SinasDownloadedFiles",
        )
        transformed_files_raw = await transformer.run_handler(
            params=downloaded_files,
            dataframe_model_fqcn="sinas.sinas_models.SinasModel",
            filename=list(self.config.sinas.raw_objects.keys())[0],
            separator=" ",
            transformed_model_fqcn="sinas.sinas_models.SinasTransformedFiles",
        )
        transformed_files = cast(SinasTransformedFiles, transformed_files_raw)
        await uploader.run_handler(transformed_files)
