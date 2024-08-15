import api.asu_api as asu_api

class TermsServices:
    def __init__(self):
        self._api = asu_api.AsuApi()
        self._terms = self._api.get_terms()

    def is_term_exists(self, term_code) -> bool:
        data = self._terms

    def get_term_code(self, label) -> str:
        data = self._terms
        pass

    def is_current_term(self, term_code) -> bool:
        data = self._terms
        pass
