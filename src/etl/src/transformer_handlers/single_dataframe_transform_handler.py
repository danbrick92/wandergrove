from pathlib import Path
from typing import Type
from utils.base_handler import BaseHandler
import polars as pl
from pydantic import BaseModel
from utils.base_dataframe_model import BaseDataframeModel
from utils.reflection import get_class_fqcn


class SingleDataframeTransformHandler(BaseHandler):
    async def run_handler(
        self, 
        params: BaseModel,
        dataframe_model_fqcn: str,
        filename: str,
        separator: str,
        transformed_model_fqcn: str
    ) -> BaseModel:
        self.log("Loading dataframe into memory", details={"filename": filename})
        df = self._load_df(getattr(params, filename), separator)
        df_model = self._load_dataframe_model_fqcn(dataframe_model_fqcn)
        
        self.log("Validating dataframe against single schema", details={"schema": dataframe_model_fqcn})
        self._validate(df, df_model)
        
        self.log("Setting up transformed model", details={"transformed_model": transformed_model_fqcn})
        model_cls = self._load_transformed_model_fqcn(transformed_model_fqcn)
        return model_cls(**{filename: df})

    def _load_df(self, file: bytes | Path, separator: str) -> pl.DataFrame:
        return pl.read_csv(file, separator=separator, infer_schema=False, quote_char=None)

    def _validate(self, df: pl.DataFrame, dataframe_model: BaseDataframeModel) -> None:
        dataframe_model.validate(df)
        dataframe_model.post_validate(df)

    def _load_dataframe_model_fqcn(self, dataframe_model_fqcn: str) -> BaseDataframeModel:
        model_cls = get_class_fqcn(dataframe_model_fqcn, as_instance=False)
        if not issubclass(model_cls, BaseDataframeModel):
            raise TypeError(f"{model_cls} is not a BaseDataframeModel")
        return model_cls

    def _load_transformed_model_fqcn(self, transformed_model_fqcn: str) -> Type[BaseModel]:
        model_cls = get_class_fqcn(transformed_model_fqcn, as_instance=False)
        if not issubclass(model_cls, BaseModel):
            raise TypeError(f"{model_cls} is not a BaseModel")
        return model_cls
