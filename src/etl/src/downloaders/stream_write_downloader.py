import aiofiles  # type:ignore
from pathlib import Path
import httpx
from utils.raw_object import RawObject
from downloaders.base_downloader import BaseDownloader


class StreamWriteDownloader(BaseDownloader):
    async def _download(self, raw_obj: RawObject) -> Path:
        async with httpx.AsyncClient() as client:
            async with client.stream("GET", raw_obj.url, timeout=raw_obj.timeout) as response:
                response.raise_for_status()
                async with aiofiles.open(raw_obj.path, mode=raw_obj.mode) as f:
                    async for chunk in response.aiter_bytes(chunk_size=64 * 1024):
                        await f.write(chunk)
        
        return raw_obj.path
