import logging

class LoggerManager:
    _loggers = {}

    @staticmethod
    def get_logger(name: str, level=logging.INFO):
        if name in LoggerManager._loggers:
            return LoggerManager._loggers[name]

        logger = logging.getLogger(name)
        logger.setLevel(level)

        if not logger.handlers:
            ch = logging.StreamHandler()
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            ch.setFormatter(formatter)
            logger.addHandler(ch)

        LoggerManager._loggers[name] = logger
        return logger