import os, sys, csv, requests
from typing import Any, List
from utils.my_logger import log
from utils.file_name import fn

class exportWriter:
    def __init__(self):
        self._PROJECT_ROOT = self._retrive_project_root() # Project Root
        self._EXPORT_ROOT = os.path.join(self._PROJECT_ROOT, 'exports', fn.get_datetime_str())
        self.EXPORT_PATH_csv = os.path.join(self._EXPORT_ROOT, f'{fn.get_csv_filename()}.csv')

        log.warning(f"Your exported csv file will be saved at path: {self.EXPORT_PATH_csv}")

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


    def _check_if_file_exists(self, export_path) -> bool:
        return os.path.isfile(export_path)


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
        if is_remove_existing_file and self._check_if_file_exists(export_path=self.EXPORT_PATH_csv):
            log.critical(f"Export File already exists: {self.EXPORT_PATH_csv}, this operation will remove the file")
            log.critical("Press Enter to continue, or Ctrl+C to cancel.")
            input()
            os.remove(self.EXPORT_PATH_csv)
        # Open the file in append mode
        with open(self.EXPORT_PATH_csv, mode='a', newline='') as file:
            writer = csv.writer(file, quoting=csv.QUOTE_ALL)
            writer.writerows(data)


    def download_file(self, url, file_name, is_remove_existing_file : bool = False) -> bool:
        self._create_if_export_folder_not_exists()
        EXPORT_PATH = os.path.join(self._EXPORT_ROOT, file_name)
        if is_remove_existing_file and self._check_if_file_exists(export_path=EXPORT_PATH):
            log.critical(f"Export File already exists: {EXPORT_PATH}, this operation will remove the file")
            log.critical("Press Enter to continue, or Ctrl+C to cancel.")
            input()
            os.remove(EXPORT_PATH)
        try:
            headers = {
                'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
                'accept-language': 'en-US,en;q=0.9',
                'cache-control': 'no-cache',
                'pragma': 'no-cache',
                'priority': 'u=0, i',
                'sec-ch-ua': '"Not)A;Brand";v="99", "Microsoft Edge";v="127", "Chromium";v="127"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-platform': '"Windows"',
                'sec-fetch-dest': 'document',
                'sec-fetch-mode': 'navigate',
                'sec-fetch-site': 'none',
                'sec-fetch-user': '?1',
                'upgrade-insecure-requests': '1',
                'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0',
            }
            # Send a GET request to the URL
            response = requests.get(url, headers=headers, stream=True)
            response.raise_for_status()  # Raise an error for bad responses
            
            # Open the file in binary write mode and save the content
            with open(EXPORT_PATH, 'wb') as file:
                for chunk in response.iter_content(chunk_size=8192): 
                    file.write(chunk) 
            
            log.info(f"Syllbus downloaded successfully and saved to {EXPORT_PATH}")
        except Exception as e:
            log.error(f"Failed to download the syllbus: {e}")
            return False

         # Check if the file is a PDF
        def is_pdf_by_signature(file_path) -> bool:
            try:
                with open(file_path, 'rb') as file:
                    # Read the first 4 bytes of the file
                    header = file.read(4)
                    # Check if the file starts with the PDF signature
                    return header == b'%PDF'
            except FileNotFoundError:
                print(f"{file_path} does not exist.")
                return False
        if not is_pdf_by_signature(EXPORT_PATH):
            os.rename(EXPORT_PATH, EXPORT_PATH + '.unknown')
            log.warning(f"Downloaded file may not a PDF, renamed as {EXPORT_PATH}.unknown")
            return False
        return True

ew_instance = exportWriter()