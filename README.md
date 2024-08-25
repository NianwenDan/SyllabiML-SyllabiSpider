# ML-SyllabusSpider

This project automates the process of downloading ASU class search details and instructors' published syllabi.

## Quick Start

### 1. Install Python

Ensure you have [Python](https://www.python.org/) installed on your system.

### 2. Download the Source Code

To get the latest version of the project, visit the [Releases](https://github.com/NianwenDan/ML-SyllabusSpider/releases) page and download the most recent release. You have the option to download it in either .zip or .tar.gz format—both formats contain the same files, so feel free to choose the one that best suits your needs.

### 3. Unzip and Navigate to the Project Directory

Unzip the downloaded folder and navigate to the `ML-SyllabusSpider-{Version Number}` directory.

### 4. Create and activate a Python Virtual Environment

Create a virtual environment for the project using the following command:

```bash
python3 -m venv <myenvname>
```

Activate the  virtual environment

```bash
source .venv/bin/activate
```

To verify you have successfully activated the virtual environment, you should see your command line has `.venv` sign.

> Note: The command might vary depending on your operating system (Windows, Linux, etc.).

### 5. Navigate to the `src` Directory

Change your current directory to the `src` directory inside the project.

```bash
cd src
```

### 6. Create and Configure `config.ini`

Create a new file named `config.ini` in the `src` directory and add the following content:

```ini
[SCRAPE CONFIG]
School = asu
Term = Fall 2024
SubjectCode = CSE
CatalogNbr = *
```

This configuration will download all `CSE` courses for Fall 2024.

To download a specific course, such as `EEE 120`, modify the configuration as follows:

```ini
[SCRAPE CONFIG]
School = asu
Term = Fall 2024
SubjectCode = EEE
CatalogNbr = 120
```

### 7. Install Required Packages

Install the necessary packages by running:

```bash
pip install -r requirements.txt
```

### 8. Check your file structure

Make sure you placed configuration file in right place!

Please note, when running the program, it does not automatically change your working directory to the `src` directory. Therefore, before running the program, make sure to manually navigate to the `src` directory if you need to add a configuration file or execute any scripts.

```
.
├── README.md
└── src  <-- Your current work directory should be here now!
    ├── api
    │   ├── __init__.py
    │   └── asu_api.py
    ├── cli.py
    ├── config.full.ini.example
    ├── config.ini  <-- Make sure this file exists
    ├── config.py
    ├── main.py
    ├── requirements.txt
    ├── services
    │   ├── __init__.py
    │   └── asu
    │       ├── classes_service.py
    │       └── ....
    └── utils
        ├── __init__.py
        ├── export_writer.py
        └── ....
```

### 8. Run the Program and View the Output

Execute the program. It will first validate the `Term` and `SubjectCode` and then begin downloading the specified courses.

```bash
python3 main.py
```

> **Note:** If `school_catalogNbr` contains `*` or any illegal characters for filenames, they will be automatically replaced with `.`.


### 9. Check the output

As shown in the tree structure below, all exported files should be located in the exports folder, and all log files should be stored in the logs folder within the **project's root directory**.

```
.
├── exports
│   └── 2024-08-24_22-15-36
│       ├── 2024-08-24_22-15-36_ASU_Fall 2024_CSE_..log
│       ├── ASU_Fall 2024_CSE_..csv
│       ├── ASU_Fall2024_2247_60455_CSE230.pdf.unknown
│       ├── ASU_Fall2024_2247_60456_CSE310.pdf
│       └── ....
│
├── logs
│   └── 2024-08-24_22-15-36_ASU_Fall 2024_CSE_..log
├── README.md
└── src
    └── ....
```