from utils.base_handler import BaseHandler
from utils.download_handler import DownloadHandler
from natural_earth_physical.natural_earth_physical_upload_handler import NaturalEarthPhysicalUploadHandler
from natural_earth_physical.natural_earth_physical_transformer import NaturalEarthPhysicalTransformer


class NaturalEarthPhysicalPipelineHandler(BaseHandler):
    async def run_handler(self) -> None:
        downloader = DownloadHandler(self.context)
        transformer = NaturalEarthPhysicalTransformer(self.context)
        uploader = NaturalEarthPhysicalUploadHandler(self.context)

        downloaded_files = await downloader.run_handler(
            downloader_fqcn="downloaders.stream_write_downloader.StreamWriteDownloader",
            raw_objects=self.config.natural_earth_physical.raw_objects,
            files_model_fqcn="natural_earth_physical.natural_earth_physical_models.NaturalEarthPhysicalDownloadedFiles",
        )
        transformed_files = await transformer.run_handler(
            params=downloaded_files,
            unzip_path=self.config.natural_earth_physical.get_raw_objects(self.config.raw_data_path)["10m_physical_zip"].path.parent.joinpath("unzipped")
        )
        await uploader.run_handler(transformed_files)
