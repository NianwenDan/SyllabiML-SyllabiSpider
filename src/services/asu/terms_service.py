import api.asu_api as asu_api
from utils.my_logger import log

class TermsServices:
    def __init__(self):
        self._api = asu_api.AsuApi()
        self._terms = self._api.get_terms()

    def is_term_exists(self, term_code) -> bool:
        data = self._terms
        try:
            for term in data['fullList']:
                if term['value'] == term_code:
                    return True
        except Exception as e:
            log.warning(f"An error occurred: {e}")
        return False
        

    def get_term_code(self, label) -> str:
        data = self._terms
        label = label.lower()
        try:
            for term in data['fullList']:
                if term['label'].lower() == label:
                    return term['value']
        except Exception as e:
            log.warning(f"An error occurred: {e}")
        return None
    
    def get_term_label(self, term_code) -> str:
        data = self._terms
        try:
            for term in data['fullList']:
                if term['value'] == term_code:
                    return term['label']
        except Exception as e:
            log.warning(f"An error occurred: {e}")
        return None


    def is_current_term(self, term_code) -> bool:
        '''
        Check if the term is the current term

        @param term_code: The term code to check, ex: 2247, 2244
        '''
        data = self._terms
        try:
            current_term_code = data['currentTerm'][0]['value']
            if current_term_code == term_code:
                return True
        except Exception as e:
            log.warning(f"An error occurred: {e}")
        return False
