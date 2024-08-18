import os, sys, csv
from typing import Any, List
from utils.my_logger import log
from utils.file_name import fn
from config import configuration

class exportWriter:
    def __init__(self):
        self._PROJECT_ROOT = self._retrive_project_root() # Project Root
        self._EXPORT_ROOT = self._PROJECT_ROOT
        # override the export folder path
        self._override_export_root()

        self._EXPORT_PATH = os.path.join(self._EXPORT_ROOT, f'{fn.get_filename()}.csv')

    def _retrive_project_root(self) -> str:
        current_file_path = os.path.abspath(__file__)
        src_directory = os.path.dirname(current_file_path)
        project_root = os.path.dirname(src_directory)
        parent_of_project_root = os.path.dirname(project_root)
        return parent_of_project_root
    

    def _create_if_export_folder_not_exists(self) -> None:
        try:
            os.makedirs(self._EXPORT_ROOT, exist_ok=True)
        except Exception as e:
            log.error(f"An error occurred while creating the export folder: {e}")
            log.critical("Program Stoped due to an error")
            sys.exit(1)


    def _check_if_file_exists(self) -> bool:
        return os.path.isfile(self._EXPORT_PATH)


    def _override_export_root(self) -> None:
        user_export_root = configuration.get_config('APP CONFIG', 'ScrapeExportPath', False)
        if user_export_root:
            self._EXPORT_ROOT = user_export_root
            self._EXPORT_PATH = os.path.join(self._EXPORT_ROOT, f'{fn.get_filename()}.csv')


    def set_export_folderName(self, export_folder_name: str) -> None:
        self._EXPORT_ROOT = os.path.join(self._PROJECT_ROOT, export_folder_name)
        self._EXPORT_PATH = os.path.join(self._EXPORT_ROOT, f'{fn.get_filename()}.csv')
        # In case user wants to override the export folder path
        self._override_export_root()

    
    def print_export_folder_path(self) -> None:
        log.warning(f"Your export file will be saved at path: {self._EXPORT_PATH}")


    def append_to_csv(self, data: List[List[Any]], is_remove_existing_file : bool = False) -> None:
        """
        Appends an array of data to a CSV file.

        Parameters:
        - file_path (str): The path to the CSV file.
        - data (List[List[Any]]): The data to append, where each inner list represents a row.

        Returns:
        - None
        """
        self._create_if_export_folder_not_exists()
        if is_remove_existing_file and self._check_if_file_exists():
            log.critical(f"Export File already exists: {self._EXPORT_PATH}, this operation will remove the file")
            log.critical("Press Enter to continue, or Ctrl+C to cancel.")
            input()
            os.remove(self._EXPORT_PATH)
        # Open the file in append mode
        with open(self._EXPORT_PATH, mode='a', newline='') as file:
            writer = csv.writer(file, quoting=csv.QUOTE_ALL)
            writer.writerows(data)

ew_instance = exportWriter()