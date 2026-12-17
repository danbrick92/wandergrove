from abc import ABC, abstractmethod
from typing import Any
from utils.context_constructor import ContextConstructor


class BaseHandler(ContextConstructor, ABC):
    @abstractmethod
    def run_handler(self, *args: Any, **kwargs: Any) -> Any: ...
