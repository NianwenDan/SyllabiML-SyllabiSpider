import services.asu.classes_service as asu_classes_service


def main():
    cse205ClassSearch = asu_classes_service.ClassesService(term='2247', subject='CSE', catalogNbr='205')


if __name__ == "__main__":
    main()
