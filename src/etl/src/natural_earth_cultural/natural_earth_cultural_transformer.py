from pathlib import Path
import io
import os
import zipfile

from utils.base_handler import BaseHandler
from natural_earth_cultural.natural_earth_cultural_models import (
    NaturalEarthCulturalDownloadedFiles,
    NaturalEarthCulturalTransformedFiles,
)


class NaturalEarthCulturalTransformer(BaseHandler):
    async def run_handler(
        self, params: NaturalEarthCulturalDownloadedFiles, unzip_path: Path
    ) -> NaturalEarthCulturalTransformedFiles:
        self.log("Unzipping Natural Earth Cultural files")
        self._unzip(params.ne_10m_cultural_zip, unzip_path)

        self.log("Collecting paths of all shapefiles in the unzipped directory")
        shapefile_paths = self._collect_shapefile_paths(unzip_path)
        return NaturalEarthCulturalTransformedFiles(shapefile_paths=shapefile_paths)

    def _unzip(self, path_or_data: bytes | Path, unzip_path: Path) -> None:
        if isinstance(path_or_data, bytes):
            with zipfile.ZipFile(io.BytesIO(path_or_data), "r") as archive:
                archive.extractall(unzip_path)
        elif isinstance(path_or_data, Path):
            with zipfile.ZipFile(path_or_data, "r") as archive:
                archive.extractall(unzip_path)
        else:
            raise ValueError("Invalid input type. Expected bytes or Path.")

    def _collect_shapefile_paths(self, unzip_path: Path) -> list[Path]:
        shapefile_paths = []
        for root, dirs, files in os.walk(unzip_path):
            for file in files:
                if file.endswith(".shp"):
                    shapefile_paths.append(Path(root) / file)
        return shapefile_paths
