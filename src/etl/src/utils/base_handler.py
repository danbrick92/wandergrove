from abc import ABC, abstractmethod
import sys
from pathlib import Path
from typing import Any
from utils.raw_object import RawObject
from utils.context_constructor import ContextConstructor


class BaseHandler(ContextConstructor, ABC):
    @abstractmethod
    def run_handler(self, *args: Any, **kwargs: Any) -> Any: ...
    
    def _get_raw_objects_to_download(self, raw_objects: dict[str, RawObject]) -> dict[str, RawObject]:
        raw_objects_to_download: dict[str, RawObject] = {}
        self.log("Checking what objects need to be downloaded", details={"n": len(raw_objects)})
        for k, v in raw_objects.items():
            v.set_path(
                self.config.raw_data_path, 
                self.config.globi_interactions.source_name, 
                self.context.dt_str
            )
            if not self._local_file_exists(v.path):
                raw_objects_to_download[k] = v

        self.log("Found raw objects that need to be downloaded", details={"n": len(raw_objects_to_download)})
        return raw_objects_to_download
    
    def _exit_if_nothing_to_download(self, raw_objects: dict[str, RawObject]) -> None:
        if len(raw_objects) == 0:
            self.log(
                "All files already downloaded locally", 
                details={"files": [f.path for f in raw_objects.values()]})
            sys.exit(0)

    def _local_file_exists(self, expected_path: Path) -> bool:
        if expected_path.exists() and expected_path.is_file():
            return True
        return False
