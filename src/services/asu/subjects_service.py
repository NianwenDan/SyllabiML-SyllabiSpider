import api.asu_api as asu_api
from utils.my_logger import log

class SubjectsServices:
    def __init__(self, term_code : str):
        self._api = asu_api.AsuApi()
        self._subjects = self._api.get_subjects(term = term_code)

    def is_subject_exists(self, subject_code) -> bool:
        data = self._subjects
        try:
            for subject in data:
                if subject['CODE'] == subject_code:
                    return True
        except Exception as e:
            log.error(f"An error occurred: {e}")
        return False
    
    def get_subject_name(self, subject_code) -> str:
        data = self._subjects
        try:
            for subject in data:
                if subject['CODE'] == subject_code:
                    return subject['SUBJECT']
        except Exception as e:
            log.error(f"An error occurred: {e}")
        return None
    
    def get_subject_description(self, subject_code) -> str:
        data = self._subjects
        try:
            for subject in data:
                if subject['CODE'] == subject_code:
                    return subject['DESCR']
        except Exception as e:
            log.error(f"An error occurred: {e}")
        return None