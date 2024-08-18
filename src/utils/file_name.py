from datetime import datetime
import re
from config import configuration

class FileName:
    def __init__(self):
        self._FILENAME = self._generate_filename()
    
    def _generate_filename(self) -> str:
        # Get the current date and time in the local timezone
        now = datetime.now()
        # Format the date and time according to the required pattern
        date_time_str = now.strftime('%Y-%m-%d_%H-%M-%S')
        # Construct the final string

        school_name = configuration.get_config('SCRAPE CONFIG', 'School', True)
        school_term = configuration.get_config('SCRAPE CONFIG', 'Term', True)
        school_subject = configuration.get_config('SCRAPE CONFIG', 'SubjectCode', True)
        school_catalogNbr = configuration.get_config('SCRAPE CONFIG', 'CatalogNbr', True)
        filename = f'{date_time_str}_{school_name}_{school_term}_{school_subject}_{school_catalogNbr}'
        return filename
    
    def _sanitize_filename(self) -> str:
        # Define a regex pattern to match illegal characters
        illegal_chars = r'[\/:*?"<>|]'
        
        # Replace illegal characters with an underscore
        sanitized_filename = re.sub(illegal_chars, '.', self._FILENAME)
        self._FILENAME = sanitized_filename
    
    def set_prefix(self, prefix: str) -> None:
        self._FILENAME = f'{prefix}_{self._FILENAME}'

    def set_suffix(self, suffix: str) -> None:
        self._FILENAME = f'{self._FILENAME}_{suffix}'

    def get_filename(self) -> str:
        # Sanitize the filename
        self._sanitize_filename()
        return self._FILENAME
    
fn = FileName()