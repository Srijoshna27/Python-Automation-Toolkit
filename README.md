# Python Automation Toolkit

## Overview

Python Automation Toolkit is a menu-driven automation application developed using Python. The project provides utilities for file management, data processing, email automation, API integrations, and task scheduling. It helps automate repetitive tasks and improve workflow efficiency through reusable scripts.

---

## Features

### File Management

* Organize files automatically based on file extensions
* Bulk rename files using custom prefixes

### Data Processing

* Process and clean CSV files
* Generate cleaned CSV outputs
* Analyze Excel datasets
* Generate summary statistics and export processed Excel files

### API Integrations

* Fetch GitHub repository information using GitHub API
* Retrieve real-time weather information using OpenWeather API

### Email Automation

* Send emails using Gmail SMTP
* Secure authentication using Gmail App Passwords

### Task Scheduling

* Schedule and execute automated tasks at fixed intervals
* Support recurring automation workflows

---

## Project Structure

```text
python_automation_toolkit/
│
├── api_utils/
│   ├── github_api.py
│   ├── weather_api.py
│   └── email_sender.py
│
├── data_utils/
│   ├── csv_processor.py
│   └── excel_processor.py
│
├── file_utils/
│   ├── organizer.py
│   └── renamer.py
│
├── scheduler/
│   └── task_scheduler.py
│
├── utils/
│   ├── helpers.py
│   └── logger.py
│
├── tests/
│
├── outputs/
│   ├── cleaned_data.csv
│   ├── employees_output.xlsx
│   └── repos.json
│
├── sample_data.csv
├── employees.xlsx
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Technologies Used

* Python 3.x
* Pandas
* Requests
* OpenPyXL
* Schedule
* SMTP
* GitHub REST API
* OpenWeather API

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd python_automation_toolkit
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

```bash
python main.py
```

You will see:

```text
===== Python Automation Toolkit =====

1. Organize Files
2. Rename Files
3. Process CSV
4. Process Excel
5. GitHub API
6. Send Email
7. Weather Report
8. Scheduler
9. Exit
```

---

## Module Descriptions

### 1. File Organizer

Organizes files into folders based on file extensions.

### 2. File Renamer

Renames multiple files using a user-defined prefix.

### 3. CSV Processor

Loads CSV files, cleans data, and saves processed output.

### 4. Excel Processor

Loads Excel datasets, generates summary statistics, and exports results.

### 5. GitHub API

Retrieves public repository information for a specified GitHub user.

### 6. Email Automation

Sends emails using Gmail SMTP and App Password authentication.

### 7. Weather API

Displays current weather information for a specified city using OpenWeather API.

### 8. Task Scheduler

Schedules and executes automated tasks at configurable intervals.

---

## Sample Outputs

### CSV Processing

```text
Saved to outputs/cleaned_data.csv
```

### Excel Processing

```text
Saved to outputs/employees_output.xlsx
```

### GitHub API

```text
Total repositories: 8
Repository data saved to outputs/repos.json
```

### Email_Automation

```text
 Email Sent Successfully
```

### Weather API

```text
City: Hyderabad
Temperature: 29.47°C
Humidity: 57%
Condition: overcast clouds
```

---

## Software Engineering Concepts Applied

* Object-Oriented Programming (OOP)
* Exception Handling
* Modular Programming
* API Integration
* File Handling
* Logging
* Automation Scripting
* Data Processing
* Reusable Code Design

---

## Future Enhancements

* GUI using Tkinter or PyQt
* Database Integration
* Cloud Deployment
* Automated Report Generation
* Multi-user Authentication
* Email Attachments Support

---

## Author

SriJoshna Bangari

B.Tech Computer Science and Engineering

Python Automation Toolkit – Personal Project
