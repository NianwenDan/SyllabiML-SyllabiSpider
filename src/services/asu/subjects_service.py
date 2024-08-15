import api.asu_api as asu_api

class SubjectsServices:
    def __init__(self, term_code : str):
        self._api = asu_api.AsuApi()
        self._subjects = self._api.get_subjects(term = term_code)

    def is_subject_exists(self, subject_code) -> bool:
        data = self._subjects
        pass