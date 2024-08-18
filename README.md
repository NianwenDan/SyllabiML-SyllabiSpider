# ML-SyllabusSpider

## Quick Start

### 1. Install Python

Ensure you have [Python](https://www.python.org/) installed on your system.

### 2. Download the Source Code

Click the green `Code` button at the top right of this repository, then select `Download ZIP` to download the source code.

### 3. Unzip and Navigate to the Project Directory

Unzip the downloaded folder and navigate to the `ML-SyllabusSpider-main` directory.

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

### 8. Run the Program and View the Output

Execute the program. It will first validate the `Term` and `SubjectCode` and then begin downloading the specified courses.

The output data will be saved by default in the following format:

```
{Project Root Dir}/exports/{date_time_str}_{school_name}_{school_term}_{school_subject}_{school_catalogNbr}.csv
```

Log files will be stored at:

```
{Project Root Dir}/{date_time_str}_{school_name}_{school_term}_{school_subject}_{school_catalogNbr}.log
```

> **Note:** If `school_catalogNbr` contains `*` or any illegal characters for filenames, they will be automatically replaced with `.`.