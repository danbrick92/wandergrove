from utils.base_handler import BaseHandler
from utils.download_handler import DownloadHandler
from natural_earth_cultural.natural_earth_cultural_transformer import NaturalEarthCulturalTransformer
from natural_earth_cultural.natural_earth_cultural_upload_handler import NaturalEarthCulturalUploadHandler


class NaturalEarthCulturalPipelineHandler(BaseHandler):
    async def run_handler(self) -> None:
        downloader = DownloadHandler(self.context)
        transformer = NaturalEarthCulturalTransformer(self.context)
        uploader = NaturalEarthCulturalUploadHandler(self.context)

        downloaded_files = await downloader.run_handler(
            downloader_fqcn="downloaders.stream_write_downloader.StreamWriteDownloader",
            raw_objects=self.config.natural_earth_cultural.raw_objects,
            files_model_fqcn="natural_earth_cultural.natural_earth_cultural_models.NaturalEarthCulturalDownloadedFiles",
        )
        transformed_files = await transformer.run_handler(
            params=downloaded_files,
            unzip_path=self.config.natural_earth_cultural.get_raw_objects(self.config.raw_data_path)[
                "10m_cultural_zip"
            ].path.parent.joinpath("unzipped"),
        )
        await uploader.run_handler(transformed_files)
