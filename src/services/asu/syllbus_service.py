import api.asu_api as asu_api
from utils.my_logger import log
from bs4 import BeautifulSoup
from urllib.parse import urlparse
from utils.export_writer import ew_instance as ew
import re

class SyllabusService:
    def __init__(self, term_code : str, class_number : str):
        self._api = asu_api.AsuApi()
        self._term_code = term_code
        self._class_number = class_number
        self._response_content = self._api.get_syllabus(term=term_code, classNbr=class_number)
        self._syllabus_external_link = self.get_syllabus_external_link()
        self._is_download_successful = None


    def get_syllabus_external_link(self) -> str:
        soup = BeautifulSoup(self._response_content, 'html.parser')
        # Find the first anchor tag within an element with class 'disclaimerContent'
        link = soup.select_one('.disclaimerContent a')
        # Extract the href attribute
        href = link['href'] if link else None
        if not href:
            log.debug("Original (Raw Bytes) HTML Content: \n" + self._response_content)
            log.warning(f"External Syllabus Link Not Found for Term: {self._term_code}, Class Number: {self._class_number}")
        else:
            if not href.startswith(('http://', 'https://')):
                href = f'https://webapp4.asu.edu{href}'
        return href
    
    def is_asu_bookstore_url(self) -> bool:
        if not self._syllabus_external_link:
            return False
        if 'webapp4.asu.edu' in self._syllabus_external_link:
            return True
        return False
    
    def _file_type(self) -> int:
        if not self._syllabus_external_link: return -1
        # Parse the URL to extract the domain
        parsed_url = urlparse(self._syllabus_external_link)
        domain = parsed_url.netloc
        
        # Check the domain and return the corresponding value
        if domain == 'webapp4.asu.edu':
            return 0
        elif domain == 'docs.google.com':
            return 1
        else:
            return -1
        
    def download_syllbus(self, filename) -> bool:
        if not self._syllabus_external_link: return False
        file_type = self._file_type()
        if file_type == 0: # ASU Bookstore
            ew.download_file(url=self._syllabus_external_link, file_name=f'{filename}.pdf')
        elif file_type == 1: # Google Docs
            # Use regex to find the document ID in the URL
            match = re.search(r'/document/d/([a-zA-Z0-9_-]+)', self._syllabus_external_link)
            if not match:
                log.error(f"Fail to extract Google Docs document id: {self._syllabus_external_link}")
                self._is_download_successful = False
                return False
            else:
                document_id = match.group(1)
                google_docs_download_link = f'https://docs.google.com/document/u/0/export?format=pdf&id={document_id}'
                ew.download_file(url=google_docs_download_link, file_name=f'{filename}.pdf')
        else:
            log.error(f"Unknown File Type for Syllabus External Link: {self._syllabus_external_link}")
            self._is_download_successful = False
            return False
        
        self._is_download_successful = True
        return True
    
    def is_download_successful(self) -> bool:
        return self._is_download_successful