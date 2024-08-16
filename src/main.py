import services.asu as asu_services
from utils.my_logger import log
import utils.export_writer as export_writer


def main():
    classSearch = asu_services.ClassesService(term='2247', subject='CSE', catalogNbr='*')
    unique_class_subject_with_numbers = classSearch.get_unique_class_subject_with_numbers()
    
    log.info(f"Found Total of {len(unique_class_subject_with_numbers)} Unique Class Number: {unique_class_subject_with_numbers}")

    ew = export_writer.exportWriter(export_folder_name="exports", export_file_prefix="SyllabusSpider-CSE")
    ew.append_to_csv([['class subject with number', 'title', 'primary component', 'credit hours', 'description']])
    for cls in unique_class_subject_with_numbers:
        part = cls.split(' ')
        subject = part[0]
        catalogNbr = part[1]
        classDetail = asu_services.CoursesService(term='2247', subject=subject, catalogNbr=catalogNbr)
        title = classDetail.get_course_long_title()
        type = classDetail.get_course_primary_component()
        hour = classDetail.get_course_hours()
        desc = classDetail.get_course_long_description()
        # print(title, type, hour, desc)
        ew.append_to_csv([[cls, title, type, hour, desc]])
    
    # classDetail = asu_services.CoursesService(term='2247', subject='CSE', catalogNbr='110')
    

if __name__ == "__main__":
    main()
