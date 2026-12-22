from abc import abstractmethod, ABC
from pathlib import Path
from utils.raw_object import RawObject
from utils.context_constructor import ContextConstructor


class BaseDownloader(ContextConstructor, ABC):
    async def download(self, raw_objects: dict[str, RawObject]) -> dict[str, bytes | Path]:
        self.log(
            "Downloading objects",
            details={"raw_objects": raw_objects}
        )
        downloads: dict[str, bytes | Path] = {}
        
        for name, download in raw_objects.items():
            self.log(
                "Downloading",
                details={"name": name, "path": str(download.path), "url": download.url},
            )
            data = await self._download(raw_obj=download)
            downloads[name] = data
        
        self.log("Completed downloading objects", details={"raw_objects": raw_objects})
        return downloads
    
    @abstractmethod
    async def _download(self, raw_obj: RawObject) -> bytes | Path:
        ...
