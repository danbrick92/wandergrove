import aiofiles  # type:ignore
from pathlib import Path
import httpx
from utils.raw_object import RawObject
from utils.context_constructor import ContextConstructor


class SimpleDownloadAndWriteHandler(ContextConstructor):
    async def download(self, raw_objects: dict[str, RawObject], source_name: str) -> dict[str, Path]:
        self.log("Downloading objects", details={"n": len(raw_objects), "source": source_name})
        downloads: dict[str, Path] = {}
        for name, download in raw_objects.items():
            download.set_path(self.config.raw_data_path, source_name, self.context.dt_str)
            download.mkdir_download_parent_path(download.path)

            self.log(
                "Downloading",
                details={"name": name, "path": str(download.path), "url": download.url, "source": source_name},
            )
            data = await SimpleDownloadAndWriteHandler.simple_download_and_write(raw_obj=download)
            downloads[name] = data

        self.log("Completed downloading objects", details={"source": source_name})
        return downloads

    #######################################################################################
    # Download routing
    #######################################################################################
    @staticmethod
    async def simple_download_and_write(raw_obj: RawObject) -> Path:
        async with httpx.AsyncClient() as client:
            response = await client.get(raw_obj.url, timeout=raw_obj.timeout)
            response.raise_for_status()

        async with aiofiles.open(raw_obj.path, mode=raw_obj.mode) as f:
            await f.write(response.content)

        return raw_obj.path
