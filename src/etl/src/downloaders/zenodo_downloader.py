from pathlib import Path
import zenodo_get  # type: ignore
from utils.raw_object import RawObject
from downloaders.base_downloader import BaseDownloader


class ZenodoDownloader(BaseDownloader):
    async def _download(self, raw_obj: RawObject) -> Path:
        record = raw_obj.url.split("https://zenodo.org/records/")[1].split("/")[0]

        zenodo_get.download(
            record_or_doi=record,
            output_dir=raw_obj.path.parent,
            file_glob=raw_obj.filename,
            timeout=raw_obj.timeout
        )

        return raw_obj.path
