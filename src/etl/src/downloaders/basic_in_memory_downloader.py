import httpx
from utils.raw_object import RawObject
from downloaders.base_downloader import BaseDownloader


class BasicInMemoryDownloader(BaseDownloader):
    async def _download(self, raw_obj: RawObject) -> bytes:
        async with httpx.AsyncClient() as client:
            response = await client.get(raw_obj.url, timeout=raw_obj.timeout)
            response.raise_for_status()

        return response.content
