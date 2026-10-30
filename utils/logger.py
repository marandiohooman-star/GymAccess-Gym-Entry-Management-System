import logging
import sys



class Logger:
    logging.basicConfig(level = logging.INFO ,
                    format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s' ,
                    handlers = [logging.FileHandler("logs/member.log", encoding="utf-8"),
                    logging.StreamHandler()] ,
                    force = True
                    )

    @staticmethod
    def info(message):
        logging.info(message)
    @staticmethod
    def error(message):
        logging.error(message)
    @staticmethod
    def debug(message):
        logging.debug(message)
    @staticmethod
    def warning(message):
        logging.warning(message)