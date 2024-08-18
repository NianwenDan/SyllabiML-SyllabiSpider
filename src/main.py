import services.asu as asu_services
from utils.my_logger import log
from utils.export_writer import ew_instance as ew
from config import configuration
import sys


__version__ = "1.0"


def validate_and_find_term(term: str) -> (str):
    termService = asu_services.TermsServices()
    if len(term) == 4 and term.isdigit(): # Provided Term Code, Check if it's valid
        if termService.is_term_exists(term_code=term):
            term_label = termService.get_term_label(term_code=term)
            term_code = term
            log.info(f"Term {term_label} - {term_code} Successfully Validated")
            return (term_label, term_code)
    else: # Treat as Term Label, Check if it's valid
        term_code = termService.get_term_code(label=term)
        if term_code:
            term_label = term
            log.info(f"Term {term_label} - {term_code} Successfully Validated")
            return (term_label, term_code)
    log.error(f"Term {term} not found")
    sys.exit(1)


def validate_subject_code(term_code: str, subject_code: str) -> str:
    subjectService = asu_services.SubjectsServices(term_code=term_code)
    if subjectService.is_subject_exists(subject_code=subject_code):
        full_name = subjectService.get_subject_name(subject_code)
        log.info(f"Subject Code {full_name} Successfully Validated")
        return subject_code
    log.error(f"Subject Code {subject_code} not found")
    sys.exit(1)


def main():
    log.info(f"Starting ASU Scraper Version: {__version__}")
    SCHOOL = configuration.get_config('SCRAPE CONFIG', 'School', True)
    TERM = configuration.get_config('SCRAPE CONFIG', 'Term', True)
    SUBJECTCODE = configuration.get_config('SCRAPE CONFIG', 'SubjectCode', True)
    CATALOGNBR = configuration.get_config('SCRAPE CONFIG', 'CatalogNbr', True)

    log.info(f"Retrived Following Configuration: School: {SCHOOL}, Term: {TERM}, SubjectCode: {SUBJECTCODE}, CatalogNbr: {CATALOGNBR}")

    # Validate and Find Term
    TERM = validate_and_find_term(TERM)
    TERM_LABEl = TERM[0]
    TERM_CODE = TERM[1]
    SUBJECTCODE = validate_subject_code(term_code=TERM_CODE, subject_code=SUBJECTCODE)

    classSearch = asu_services.ClassesService(term=TERM_CODE, subject=SUBJECTCODE, catalogNbr=CATALOGNBR)
    unique_class_subject_with_numbers = classSearch.get_unique_class_subject_with_numbers()
    if not unique_class_subject_with_numbers: 
        log.error("No Class Found")
        return
    unique_class_len = len(unique_class_subject_with_numbers)
    
    log.info(f"Found Total of {unique_class_len} Unique Class Number: {unique_class_subject_with_numbers}")
    log.warning("Downloading Start ...")

    ew.set_export_folderName('exports')
    ew.print_export_folder_path()
    ew.append_to_csv([['term', 'class subject with number', 'title', 'primary component', 'credit hours', 'description']])

    left_counter = unique_class_len
    for i in range(unique_class_len):
        cls = unique_class_subject_with_numbers[i]
        part = cls.split(' ')
        # SUBJECTCODE = part[0]
        catalogNbr = part[1]
        classDetail = asu_services.CoursesService(term=TERM_CODE, subject=SUBJECTCODE, catalogNbr=catalogNbr)
        title = classDetail.get_course_long_title()
        type = classDetail.get_course_primary_component()
        hour = classDetail.get_course_hours()
        desc = classDetail.get_course_long_description()
        # print(title, type, hour, desc)
        ew.append_to_csv([[TERM_LABEl, cls, title, type, hour, desc]])
        unique_class_len -= 1
        log.info(f"Left {unique_class_len} Classes to Download")
    
    log.info("Export Completed")    

if __name__ == "__main__":
    main()
