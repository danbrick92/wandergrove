from pathlib import Path
from utils.base_handler import BaseHandler
from utils.raw_object import RawObject
from typing import Any, Type
from downloaders.base_downloader import BaseDownloader
from utils.reflection import get_class_fqcn
from pydantic import BaseModel


class DownloadHandler(BaseHandler):
    async def run_handler(self, downloader_fqcn: str, raw_objects: dict[str, RawObject], files_model_fqcn: str) -> Any:
        if not self._should_download(raw_objects):
            self.log(
                "All files already downloaded locally.", 
                details={"files": [f.path for f in raw_objects.values()]})
            files: dict[str, bytes | Path] = {k: v.path for k, v in raw_objects.items()}

        else:
            downloader = self._load_downloader(downloader_fqcn)
            files = await downloader.download(raw_objects=raw_objects)

        model_cls = self._load_files_model(files_model_fqcn)
        return model_cls(**files)

    def _load_downloader(self, downloader_fqcn: str) -> BaseDownloader:
        handler_cls = get_class_fqcn(downloader_fqcn, as_instance=False)
        if not issubclass(handler_cls, BaseDownloader):
            raise TypeError(f"{handler_cls} is not a BaseDownloader")
        return handler_cls(self.context)

    def _load_files_model(self, files_model_fqcn: str) -> Type[BaseModel]:
        model_cls = get_class_fqcn(files_model_fqcn, as_instance=False)
        if not issubclass(model_cls, BaseModel):
            raise TypeError(f"{model_cls} is not a BaseModel")

        return model_cls

    def _should_download(self, raw_objects: dict[str, RawObject]) -> bool:
        for k, v in raw_objects.items():
            if not v.path.exists() or not v.path.is_file():
                return True
        return False
