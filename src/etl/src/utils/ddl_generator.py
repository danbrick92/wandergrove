import types
from typing import Union, get_args, get_origin

import patito as pt  # type: ignore
import polars as pl


POLARS_TO_SQL = {
    pl.Int8: "SMALLINT",
    pl.Int16: "SMALLINT",
    pl.Int32: "INTEGER",
    pl.Int64: "BIGINT",
    pl.UInt8: "SMALLINT",
    pl.UInt16: "INTEGER",
    pl.UInt32: "BIGINT",
    pl.UInt64: "NUMERIC(20, 0)",
    pl.Float32: "REAL",
    pl.Float64: "DOUBLE PRECISION",
    pl.Boolean: "BOOLEAN",
    pl.String: "TEXT",
    pl.Categorical: "TEXT",
    pl.Date: "DATE",
    pl.Time: "TIME",
    pl.Duration: "INTERVAL",
    pl.Binary: "BYTEA",
}


def is_nullable(annotation: object) -> bool:
    origin = get_origin(annotation)
    if origin in (Union, types.UnionType):
        return type(None) in get_args(annotation)
    return annotation is type(None)


def is_unique(field_info: object) -> bool:
    if getattr(field_info, "unique", False):
        return True
    extra = getattr(field_info, "json_schema_extra", None)
    if isinstance(extra, dict) and extra.get("unique"):
        return True
    return any(
        getattr(meta, "unique", False)
        for meta in getattr(field_info, "metadata", ())
    )


def polars_dtype_to_sql(dtype: pl.DataType) -> str:
    if isinstance(dtype, pl.Datetime):
        return "TIMESTAMPTZ" if dtype.time_zone else "TIMESTAMP"
    if isinstance(dtype, pl.Decimal):
        return f"NUMERIC({dtype.precision}, {dtype.scale})"
    if isinstance(dtype, pl.Enum):
        return "TEXT"
    if isinstance(dtype, pl.List):
        return f"{polars_dtype_to_sql(dtype.inner)}[]"  # type: ignore
    if isinstance(dtype, pl.Array):
        return f"{polars_dtype_to_sql(dtype.inner)}[{dtype.size}]"  # type: ignore
    return POLARS_TO_SQL.get(dtype, POLARS_TO_SQL.get(dtype.base_type(), "TEXT"))  # type: ignore 


def model_to_ddl(model: type[pt.Model], table_name: str) -> str:
    dtypes = model.dtypes
    lines: list[str] = []

    for col, field_info in model.model_fields.items():
        column_name = field_info.alias or col
        dtype = dtypes[col] if col in dtypes else dtypes[column_name]
        sql_type = polars_dtype_to_sql(dtype)
        parts = [f"    {column_name} {sql_type}"]

        if not is_nullable(field_info.annotation):
            parts.append("NOT NULL")
        if is_unique(field_info):
            parts.append("UNIQUE")

        lines.append(" ".join(parts))

    columns_sql = ",\n".join(lines)
    return f"CREATE TABLE {table_name} (\n{columns_sql}\n);"
