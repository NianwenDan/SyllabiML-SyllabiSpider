import api.asu_api as asu_api
from utils.my_logger import log
from bs4 import BeautifulSoup

class ClassesService:
    def __init__(self, term: str, subject: str, catalogNbr: str):
        self._api = asu_api.AsuApi()
        self._term = term
        self._subject = subject
        self._catalogNbr = catalogNbr
        self._classes_raw_data = self._api.get_classes_list(term=term, subject=subject, catalogNbr=catalogNbr) # this is the current page of classes
        self._total_classes_expected = self._get_total_classes_expected()
        self._all_classes = self._classes_raw_data.get('classes', {}) # this will store all classes
        self._fetch_additional_pages() # Fetch all classes

    def _get_classes_scroll_id(self) -> str:
        return self._classes_raw_data.get('scrollId')
    
    def _get_total_classes_expected(self) -> int:
        try:
            return self._classes_raw_data['total']['value']
        except Exception as e:
            log.error(f"An error occurred trying to retrieve expected number of classes: {e}")
        return 0
    
    def _fetch_next_page(self) -> dict:
        """Fetch the next page of classes using the scroll ID."""
        scroll_id = self._get_classes_scroll_id()
        if not scroll_id:
            return None
        next_page_data = self._api.get_classes_list(term=self._term, subject=self._subject, catalogNbr=self._catalogNbr, scrollId=scroll_id)
        return next_page_data

    def _fetch_additional_pages(self) -> None:
        """fetching additional pages if necessary."""
        while len(self._all_classes) < self._total_classes_expected:
            log.info(f'Total Number of Classes Expected: {self._total_classes_expected}')
            log.info(f'Total Number of Classes Find: {len(self._all_classes)}')

            next_page_data = self._fetch_next_page()
            if not next_page_data or 'classes' not in next_page_data or not next_page_data.get('classes'):
                log.warning(f'Note that we expected total number of {self._total_classes_expected} classes, but only find {len(self._all_classes)}. This may caused by ASU Server issue or current program issue. Please verify...')
                break
            self._all_classes.extend(next_page_data['classes'])
            self._classes_raw_data = next_page_data  # Update the raw data with the latest fetched data
    
    def _clean_html_tags(self, text: str) -> str:
        if text is None:
            return None
        soup = BeautifulSoup(text, "html.parser")
        cleaned_text = soup.get_text()
        cleaned_text = cleaned_text.strip() # strip any leading/trailing whitespace
        return cleaned_text

    def is_class_exists(self) -> bool:
        return bool(self._total_classes_expected and self._total_classes_expected > 0)
    

    def get_all_classes(self) -> list:
        try:
            return self._all_classes
        except (ValueError, AttributeError):
            log.error("An error occurred while getting total number of classes")
        return {}
    
    def get_filtered_classes(self, is_templete = False) -> dict:
        all_classes = self._all_classes
        res = []
        for c in all_classes:
            cls = {}
            cls['TERMCODE'] = c['CLAS']['STRM']
            cls['ACADCAREER'] = c['CLAS']['ACADCAREER']
            cls['SUBJECTNUMBER'] = c['SUBJECTNUMBER']
            cls['CLASSNBR'] = c['CLAS']['CLASSNBR']
            cls['TITLE'] = c['CLAS']['TITLE']
            if c['CLAS']['INSTRUCTORSLIST']:
                cls['INSTRUCTORS'] = ','.join(str(e) for e in c['CLAS']['INSTRUCTORSLIST'])
            else:
                cls['INSTRUCTORS'] = None
            cls['COMPONENT'] = c['CLAS']['DESCR2']
            if c['DAYLIST']:
                # Clean HTML from each day and filter out empty strings
                cleaned_days = [self._clean_html_tags(str(e)) for e in c['DAYLIST']]
                cleaned_days = [day for day in cleaned_days if day] # Remove empty days
                cls['DAYS'] = ','.join(cleaned_days) if cleaned_days else None
            else:
                cls['DAYS'] = None
            cls['START'] = self._clean_html_tags(c['CLAS']['STARTTIME'])
            cls['END'] = self._clean_html_tags(c['CLAS']['ENDTIME'])
            if c['LOCATIONBUILDING']:
                cls['LOCATION'] = ','.join(d['NAME'] for d in c['LOCATIONBUILDING'])
            else:
                cls['LOCATION'] = None
            cls['HOURS'] = c['HOURS']
            cls['OFFICIALSTARTDATE'] = c['CLAS']['OFFICIALSTARTDATE']
            cls['OFFICIALENDDATE'] = c['CLAS']['OFFICIALENDDATE']
            if c['HASSYLLABUS']:
                cls['SYLLABUSURL'] = f"https://webapp4.asu.edu/bookstore/viewsyllabus/{c['CLAS']['STRM']}/{c['CLAS']['CLASSNBR']}"
            else:
                cls['SYLLABUSURL'] = None
            res.append(cls)
            # If we only need the structure of the class, break the loop
            if is_templete:
                break
        res.sort(key=lambda x: int(x['SUBJECTNUMBER'].split()[1]))
        return res
    

    def get_unique_class_subject_with_numbers(self) -> list:
        """Return a list of unique class numbers."""
        res = set()
        # print(self._all_classes)
        for cls in self._all_classes:
            try:
                # print(cls)
                subject = cls['CLAS']['SUBJECT']
                catalog_number = cls['CLAS']['CATALOGNBR']
                res.add(f"{subject} {catalog_number}")
            except Exception as e:
                log.warning(f"An error occurred: {e}")
        res = sorted(list(res))
        return res
