import httpx
from utils.raw_object import RawObject
from utils.context_constructor import ContextConstructor


class SimpleDownloadInMemoryHandler(ContextConstructor):
    async def download(self, raw_objects: dict[str, RawObject], source_name: str) -> dict[str, bytes]:
        downloads: dict[str, bytes] = {}

        self.log("Downloading objects", details={"n": len(raw_objects), "source": source_name})
        for name, download in raw_objects.items():
            self.log("Downloading", details={"name": name, "url": download.url, "source": source_name})
            data = await SimpleDownloadInMemoryHandler.simple_download(raw_obj=download)
            downloads[name] = data

        self.log("Completed downloading objects", details={"source": source_name})
        return downloads

    #######################################################################################
    # Download routing
    #######################################################################################
    @staticmethod
    async def simple_download(raw_obj: RawObject) -> bytes:
        async with httpx.AsyncClient() as client:
            response = await client.get(raw_obj.url, timeout=raw_obj.timeout)
            response.raise_for_status()

        return response.content
