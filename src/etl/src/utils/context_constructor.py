from utils.context import Context
from logs.json_logger_mixin import JsonLoggingMixin


class ContextConstructor(JsonLoggingMixin):
    def __init__(self, context: Context) -> None:
        self.context = context
        self.config = context.config
        self.logger = context.logger
