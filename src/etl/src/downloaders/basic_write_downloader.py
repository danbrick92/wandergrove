import aiofiles  # type:ignore
from pathlib import Path
import httpx
from utils.raw_object import RawObject
from downloaders.base_downloader import BaseDownloader


class BasicWriteDownloader(BaseDownloader):
    async def _download(self, raw_obj: RawObject) -> Path:
        async with httpx.AsyncClient() as client:
            response = await client.get(raw_obj.url, timeout=raw_obj.timeout)
            response.raise_for_status()

        async with aiofiles.open(raw_obj.path, mode=raw_obj.mode) as f:
            await f.write(response.content)

        return raw_obj.path
