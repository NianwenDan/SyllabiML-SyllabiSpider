import services.asu as asu_services
from utils.my_logger import log
from utils.export_writer import ew_instance as ew
from config import configuration
import sys


__version__ = "2.0"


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
    SCHOOL = configuration.get_config('SCRAPE CONFIG', 'School', True).upper()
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
    log.warning("Data Received, Extracting Start ...")
    class_lists = classSearch.get_filtered_classes()
    if not class_lists: 
        log.error("No Class Found")
        return
    class_count = len(class_lists)
    
    log.info(f"Found Total of {class_count} Classes")

    # csv header
    csv_header = ['TERMLABEL']
    csv_header.extend(class_lists[0].keys())
    csv_header.append('DESCRIPTION')
    ew.append_to_csv([csv_header], is_remove_existing_file=True)

    # Save course description to reduce API calls
    course_desc = {}

    # Save syllbus failed to download
    failed_syllbus = []

    # Download and Export Start
    log.warning("Downloading Start ...")

    left_counter = class_count
    for cls in class_lists:
        details = [TERM_LABEl]
        # dict are not ordered so we can do so
        details.extend(list(cls.values()))
        if details[-1]:
            syllbus = asu_services.SyllabusService(term_code=cls['TERMCODE'], class_number=cls['CLASSNBR'])
            syllbus_download_link = syllbus.get_syllabus_external_link()
            # Download syllbus
            fn = f"{SCHOOL}_{TERM_LABEl.replace(' ', '')}_{cls['TERMCODE']}_{cls['SUBJECTNUMBER'].replace(' ', '')}_{cls['CLASSNBR']}"
            if syllbus_download_link:
                details[-1] = syllbus_download_link
                syllbus.download_syllbus(filename=fn)
            else:
                details[-1] = "http://127.0.0.1"
            # Add to failed list
            if not syllbus.is_download_successful():
                failed_syllbus.append(fn)
        # Add course description
        if cls['SUBJECTNUMBER'] not in course_desc:
            part = cls['SUBJECTNUMBER'].split(' ')
            subject_code = part[0]
            catalog_number = part[1]
            course = asu_services.CoursesService(term=cls['TERMCODE'], subject=subject_code, catalogNbr=catalog_number)
            course_desc[cls['SUBJECTNUMBER']] = course.get_course_long_description()
            details.append(course.get_course_long_description())
        else:
            details.append(course_desc[cls['SUBJECTNUMBER']])

        ew.append_to_csv([details])
        left_counter -= 1
        log.info(f"Left {left_counter} Classes to Process")
    
    log.warning(f"Exporting Failed Syllbus List: {failed_syllbus}")
    log.warning("Number of Failed Syllbus: " + str(len(failed_syllbus)))
    log.warning("Export Completed")    

if __name__ == "__main__":
    main()
