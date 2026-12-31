from pathlib import Path
from pydantic import BaseModel, ConfigDict, Field


class NaturalEarthPhysicalDownloadedFiles(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    ne_10m_physical_zip: bytes | Path = Field(alias="10m_physical_zip")


class NaturalEarthPhysicalTransformedFiles(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    shapefile_paths: list[Path]


if __name__ == "__main__":
    print("Natural Earth SQL cannot be generated statically")
