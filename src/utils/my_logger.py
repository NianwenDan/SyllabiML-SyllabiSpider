import logging
import colorlog
import os, sys
from config import configuration
from utils.file_name import fn


class my_logger:
    def __init__(self):
        self._LOG_LEVEL = logging.INFO

        self._PROJECT_ROOT = self._retrive_project_root() # Project Root
        self._EXPORT_ROOT = os.path.join(self._PROJECT_ROOT, 'logs')
        self._create_if_export_folder_not_exists()
        self._LOG_PATH = os.path.join(self._EXPORT_ROOT, f"{fn.get_datetime_str()}_{fn.get_csv_filename()}.log")

        # Let's override the log level and log path if it's set in the config file
        self._override_log_level()

        _LOG_LEVEL_NAME = logging.getLevelName(self._LOG_LEVEL)

        # create a logger
        self._logger = logging.getLogger('ROOT')
        self._logger.setLevel(self._LOG_LEVEL)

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
                                                      datefmt='%Y-%m-%d %H:%M:%S', 
                                                      log_colors=self.log_colors_config)
        _fhFormatter = logging.Formatter('[%(asctime)s] [%(filename)s:%(lineno)d] [%(module)s:%(funcName)s] [%(levelname)s]- %(message)s', datefmt='%m-%d-%Y %H:%M:%S')

        # create a console handler
        _ch = logging.StreamHandler()
        _ch.setLevel(self._LOG_LEVEL)
        _ch.setFormatter(_chFormatter)
        self._logger.addHandler(_ch)

        # create a file handler
        _fh = logging.FileHandler(self._LOG_PATH, mode='a')
        _fh.setLevel(self._LOG_LEVEL)
        _fh.setFormatter(_fhFormatter)
        self._logger.addHandler(_fh)

        self._logger.warning(f'Program Logs Level set to {_LOG_LEVEL_NAME}')
        self._logger.warning(f'Program Logs saved at {self._LOG_PATH}')


    def _create_if_export_folder_not_exists(self) -> None:
        try:
            os.makedirs(self._EXPORT_ROOT, exist_ok=True)
        except Exception as e:
            log.error(f"An error occurred while creating the export folder: {e}")
            log.critical("Program Stoped due to an error")
            sys.exit(1)
    
    def _retrive_project_root(self) -> str:
        current_file_path = os.path.abspath(__file__)
        src_directory = os.path.dirname(current_file_path)
        project_root = os.path.dirname(src_directory)
        parent_of_project_root = os.path.dirname(project_root)
        return parent_of_project_root


    def _override_log_level(self) -> None:
        user_log_level = configuration.get_config('APP CONFIG', 'LogLevel', False)
        if user_log_level:
            user_log_level = user_log_level.lower() # Convert to lower case
            if user_log_level == 'debug':
                self._LOG_LEVEL = logging.DEBUG
            elif user_log_level == 'info':
                self._LOG_LEVEL = logging.INFO
            elif user_log_level == 'warning':
                self._LOG_LEVEL = logging.WARNING
            elif user_log_level == 'error':
                self._LOG_LEVEL = logging.ERROR
            elif user_log_level == 'critical':
                self._LOG_LEVEL = logging.CRITICAL

    def return_logger(self):
        return self._logger
    
log = my_logger().return_logger()