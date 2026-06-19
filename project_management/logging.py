from rich.pretty import pretty_repr
import logging


class RichFormatter(logging.Formatter):

    def format(self, record):

        if isinstance(record.msg, (dict, list)):
            record.msg = pretty_repr(record.msg)

        return super().format(record)