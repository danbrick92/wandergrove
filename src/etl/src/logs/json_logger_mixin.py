import json
import logging
from pathlib import Path
from typing import Any, Dict, Optional

from pydantic import BaseModel


class JsonLoggingMixin:
    def __get_logger(self) -> logging.Logger:
        if not hasattr(self, "context"):
            raise AttributeError("LoggingMixin requires context attribute")
        if not isinstance(self.context.logger, logging.Logger):
            raise AttributeError("Logger is not a logger")
        return self.context.logger

    def whoami(self) -> str:
        return self.__class__.__name__

    def log(
        self,
        message: str,
        details: Optional[Dict[str, Any]] = None,
        error: Optional[Exception] = None,
        level: int = logging.INFO,
    ) -> None:
        logger = self.__get_logger()
        payload: Dict[str, Any] = {"message": message}
        if details is not None:
            payload["details"] = details
        try:
            payload["component"] = self.whoami()
        except Exception:  # pylint: disable=broad-except
            payload["component"] = "unknown"

        updated_payload = JsonLoggingMixin._serialize_payload(payload, details)
        logger.log(level, updated_payload, exc_info=error)

    @staticmethod
    def _serialize_payload(payload: Dict[str, Any], details: Optional[Dict[str, Any]]) -> str:
        """Serialize the payload. A logger must never raise into its caller."""
        try:
            return json.dumps(payload, default=JsonLoggingMixin._json_default)
        except (TypeError, ValueError):
            # Last resort: degrade to repr rather than losing the log line entirely.
            fallback = {
                "message": payload.get("message"),
                "component": payload.get("component"),
                "details_unserializable": repr(details),
            }
            return json.dumps(fallback)

    @staticmethod
    def _json_default(obj: Any) -> Any:
        """Fallback serializer for types stdlib json doesn't know about."""
        if isinstance(obj, Path):
            return str(obj)
        if isinstance(obj, BaseModel):
            # mode="json" also coerces nested Paths/datetimes inside the model
            return obj.model_dump(mode="json")
        raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")
