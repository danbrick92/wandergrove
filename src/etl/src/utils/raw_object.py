from pathlib import Path
from dataclasses import dataclass


@dataclass
class RawObject:
    url: str
    filename: str
    path: Path
    timeout: float = 10.0
    mode: str = "wb"

    @staticmethod
    def get_path(raw_data_path: Path, source_name: str, filename: str) -> Path:
        return raw_data_path.joinpath(source_name, filename)

    def exists(self) -> bool:
        return self.path.exists() and self.path.is_file()

    def mkdir_parent_path(self) -> None:
        parent = self.path.parent
        parent.mkdir(parents=True, exist_ok=True)
