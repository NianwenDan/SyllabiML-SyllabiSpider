import api.asu_api as asu_api

class ClassesService:
    def __init__(self, term : str, subject : str, catalogNbr : str):
        self._api = asu_api.AsuApi()
        self._classes = self._api.get_classes_list(term = term, subject = subject, catalogNbr = catalogNbr)


    def is_class_exists(self) -> bool:
        data = self._classes
        try:
            classes_count = data['total']['value']
            if classes_count != 0:
                return True
        except Exception as e:
            return False