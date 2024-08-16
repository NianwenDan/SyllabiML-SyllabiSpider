import os, csv
from datetime import datetime
from typing import Any, List
from utils.my_logger import log

class exportWriter:
    def __init__(self, export_folder_name: str, export_file_prefix: str):
        self._FILE_PREFIX = export_file_prefix
        self._PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # Project Root
        self._EXPORT_ROOT = os.path.join(self._PROJECT_ROOT, export_folder_name)
        self._EXPORT_PATH = os.path.join(self._EXPORT_ROOT, self._generate_filename())
        log.warning(f"Your export file will be saved at path: {self._EXPORT_PATH}")

    def _generate_filename(self) -> str:
        # Get the current date and time in the local timezone
        now = datetime.now()
        # Format the date and time according to the required pattern
        date_time_str = now.strftime('%Y-%m-%d_%H-%M-%S')
        # Construct the final string
        filename = f'{self._FILE_PREFIX}_{date_time_str}.csv'
        return filename
    
    def _create_if_export_folder_not_exists(self) -> None:
        try:
            os.makedirs(self._EXPORT_ROOT, exist_ok=True)
        except Exception as e:
            log.error(f"An error occurred while creating the export folder: {e}")
            log.critical("Program Stoped due to an error")
            os._exit(1)


    def _check_if_file_exists(self) -> bool:
        return os.path.isfile(self._EXPORT_PATH)
        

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
            log.warning(f"Export File already exists: {self._EXPORT_PATH}, this operation will remove the file")
            input("If you wish to continue, Press Enter to continue...")
            os.remove(self._EXPORT_PATH)
        # Open the file in append mode
        with open(self._EXPORT_PATH, mode='a', newline='') as file:
            writer = csv.writer(file, quoting=csv.QUOTE_ALL)
            writer.writerows(data)

# export_writer_instance = exportWriter(export_folder_name="exports", export_file_prefix="SyllabusSpider")