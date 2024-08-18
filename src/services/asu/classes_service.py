import api.asu_api as asu_api
from utils.my_logger import log

class ClassesService:
    def __init__(self, term: str, subject: str, catalogNbr: str):
        self._api = asu_api.AsuApi()
        self._term = term
        self._subject = subject
        self._catalogNbr = catalogNbr
        self._classes_raw_data = self._api.get_classes_list(term=term, subject=subject, catalogNbr=catalogNbr)
        self._total_classes_expected = self._get_total_classes_expected()
        self._all_classes = self.get_all_classes()
        self._get_complete_class_list() # Fetch all classes

    def _get_classes_scroll_id(self) -> str:
        return self._classes_raw_data.get('scrollId')
    
    def _get_total_classes_expected(self) -> int:
        try:
            return self._classes_raw_data['total']['value']
        except Exception as e:
            log.error(f"An error occurred trying to retrieve expected number of classes: {e}")
        return 0
        
    def get_all_classes(self) -> list:
        try:
            return self._classes_raw_data.get('classes', {})
        except (ValueError, AttributeError):
            log.error("An error occurred while getting total number of classes")
        return {}
    
    def _fetch_next_page(self) -> dict:
        """Fetch the next page of classes using the scroll ID."""
        scroll_id = self._get_classes_scroll_id()
        if not scroll_id:
            return None
        next_page_data = self._api.get_classes_list(term=self._term, subject=self._subject, catalogNbr=self._catalogNbr, scrollId=scroll_id)
        return next_page_data

    def _get_complete_class_list(self) -> None:
        """Return the complete list of classes, fetching additional pages if necessary."""
        while len(self._all_classes) < self._total_classes_expected:
            next_page_data = self._fetch_next_page()
            if not next_page_data or 'classes' not in next_page_data:
                break
            self._all_classes.extend(next_page_data['classes'])
            self._classes_raw_data = next_page_data  # Update the raw data with the latest fetched data
    
    def is_class_exists(self) -> bool:
        return bool(self._total_classes_expected and self._total_classes_expected > 0)
    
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
