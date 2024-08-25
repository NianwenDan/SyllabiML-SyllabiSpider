import api.asu_api as asu_api
from utils.my_logger import log
from bs4 import BeautifulSoup

class SyllabusService:
    def __init__(self, term_code : str, class_number : str):
        self._api = asu_api.AsuApi()
        self._term_code = term_code
        self._class_number = class_number
        self._response_content = self._api.get_syllabus(term=term_code, classNbr=class_number)
        self._syllabus_external_link = self.get_syllabus_external_link()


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
    
    def download_syllbus(self):
        pass