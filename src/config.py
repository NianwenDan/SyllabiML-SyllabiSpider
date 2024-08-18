import sys, os
import configparser
# from utils.my_logger import log

class config:
    def __init__(self):
        self._CONFIG_FILE_PATH = None
        # self._APP_LOG_LEVEL = None
        # self._APP_LOG_EXPORT_PATH = None
        # self._APP_SCRAPE_SPEED = None
        # self._APP_SCRAPE_EXPORT_PATH = None
        # self._SCRAPE_SCHOOL = None
        # self._SCRAPE_TERM = None
        # self._SCRAPE_SUBJECT_CODE = None
        # self._SCRAPE_CATALOG_NUMBER = None

        # Set default configuration file path
        _PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
        self._CONFIG_FILE_PATH = os.path.join(_PROJECT_ROOT, 'config.ini')

        self._CONFIG_OBJ = self._load_config()
    
    def _load_config(self):
        config_obj = configparser.ConfigParser()
        config_obj.read(self._CONFIG_FILE_PATH)
        if not os.path.exists(self._CONFIG_FILE_PATH):
            print(f"Configuration file not found at {self._CONFIG_FILE_PATH}")
            # log.error(f"Configuration file not found at {self._CONFIG_FILE_PATH}")
            sys.exit(1)
        else:
            config_obj.read(self._CONFIG_FILE_PATH)
        return config_obj
    
    def set_config_path(self, path) -> None:
        '''
        Set and override the configuration file path
        '''
        self._CONFIG_FILE_PATH = path
    
    def get_config(self, section : str, key : str, is_required : bool) -> str:
        try:
            return self._CONFIG_OBJ[section][key]
        except KeyError:
            if is_required:
                print(f"Missing {key} at section {section} in config file {self._CONFIG_FILE_PATH}")
                # log.error(f"Missing {key} at section {section} in config file {self._CONFIG_FILE_PATH}")
                sys.exit(1)
        return None


configuration = config()