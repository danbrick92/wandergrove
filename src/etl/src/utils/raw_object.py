from pathlib import Path
from pydantic import BaseModel, Field


class RawObject(BaseModel):
    url: str
    filename: str
    path: Path
    timeout: float = 10.0
    mode: str = "wb"
    metadata: dict = Field(default_factory=dict)

    @staticmethod
    def get_path(raw_data_path: Path, source_name: str, filename: str) -> Path:
        return raw_data_path.joinpath(source_name, filename)

    def exists(self) -> bool:
        return self.path.exists() and self.path.is_file()

    def mkdir_parent_path(self) -> None:
        parent = self.path.parent
        parent.mkdir(parents=True, exist_ok=True)
