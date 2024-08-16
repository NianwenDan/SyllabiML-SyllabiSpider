import logging
import colorlog
import os


class my_logger:
    def __init__(self):
        _LOG_LEVEL = logging.INFO
        _PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # Project Root
        _LOG_PATH = os.path.join(_PROJECT_ROOT, 'SyllabusSpider.log')

        # create a logger
        self._logger = logging.getLogger('ROOT')
        self._logger.setLevel(_LOG_LEVEL)

        # create a formatter
        self.log_colors_config = {
            'DEBUG': 'cyan',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'bold_red',
        }
        # self.formatter = logging.Formatter('%(asctime)s %(name)s:%(levelname)s:%(message)s', datefmt='%m-%d-%Y %H:%M:%S')
        _chFormatter = colorlog.ColoredFormatter('%(log_color)s[%(asctime)s] [%(filename)s:%(lineno)d] [%(module)s:%(funcName)s] [%(levelname)s]- %(message)s', 
                                                      datefmt='%m-%d-%Y %H:%M:%S', 
                                                      log_colors=self.log_colors_config)
        _fhFormatter = logging.Formatter('[%(asctime)s] [%(filename)s:%(lineno)d] [%(module)s:%(funcName)s] [%(levelname)s]- %(message)s', datefmt='%m-%d-%Y %H:%M:%S')

        # create a console handler
        _ch = logging.StreamHandler()
        _ch.setLevel(_LOG_LEVEL)
        _ch.setFormatter(_chFormatter)
        self._logger.addHandler(_ch)

        # create a file handler
        _fh = logging.FileHandler(_LOG_PATH, mode='a')
        _fh.setLevel(_LOG_LEVEL)
        _fh.setFormatter(_fhFormatter)
        self._logger.addHandler(_fh)

        self._logger.warning(f'Program Logs Level set to {_LOG_LEVEL}')
        self._logger.warning(f'Program Logs saved at {_LOG_PATH}')

    def return_logger(self):
        return self._logger
    
log = my_logger().return_logger()