import api.asu_api as asu_api
from utils.my_logger import log

class CoursesService:
    def __init__(self, term: str, subject: str, catalogNbr: str):
        self._api = asu_api.AsuApi()
        self._courses = self._api.get_course_detail(term=term, subject=subject, catalogNbr=catalogNbr)

    def is_course_exists(self) -> bool:
        return bool(self._courses)
    
    def get_course_long_title(self) -> str:
        data = self._courses
        try:
            return data[0]['COURSETITLELONG']
        except Exception as e:
            log.warning(f"An warning occurred: {e}")
        return None
    
    def get_course_primary_component(self) -> str:
        data = self._courses
        try:
            return data[0]['COMPONENTDESCR']
        except Exception as e:
            log.warning(f"An warning occurred: {e}")
        return None
    
    def get_course_hours(self) -> str:
        data = self._courses
        try:
            return data[0]['HOURS']
        except Exception as e:
            log.warning(f"An warning occurred: {e}")
        return None
    
    def get_course_long_description(self) -> str:
        data = self._courses
        try:
            return data[0]['DESCRLONG']
        except Exception as e:
            log.warning(f"An warning occurred: {e}")
        return None