from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field


class NaturalEarthCulturalDownloadedFiles(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    ne_10m_cultural_zip: bytes | Path = Field(alias="10m_cultural_zip")


class NaturalEarthCulturalTransformedFiles(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    shapefile_paths: list[Path]
