# DDR Report Generation System

An AI-powered document intelligence system that automatically generates comprehensive Daily Defect Reports (DDR) from inspection and thermal analysis documents.

## Overview

The DDR Report Generation System automates the process of analyzing inspection reports, extracting observations, assessing defect severity, identifying root causes, generating recommendations, and creating client-ready Word reports.

The system eliminates manual report preparation and significantly reduces report generation time while maintaining consistency and accuracy.

## Features

* Automated PDF document processing
* Observation extraction from inspection reports
* Thermal anomaly analysis
* AI-powered severity assessment
* Root cause identification
* Recommendation generation
* Structured JSON extraction pipeline
* Automatic Microsoft Word (DOCX) report generation
* End-to-end workflow automation

## System Workflow

Input Documents
→ PDF Extraction
→ Observation Processing
→ AI Analysis
→ Severity Assessment
→ Root Cause Analysis
→ Recommendation Generation
→ DOCX Report Creation

## Project Structure

```text
DDR_Generator/
│
├── input/
├── output/
├── src/
├── extracted_json/
├── main.py
├── requirements.txt
└── README.md
```

## Technologies Used

### Programming Language

* Python

### AI & NLP

* Large Language Models (LLMs)

### Document Processing

* PDF Processing Libraries
* JSON Data Extraction

### Report Generation

* python-docx
* Automated DOCX Creation

## Installation

Clone the repository:

```bash
git clone https://github.com/Prasad6145/DDR-Report-Generation-System.git
cd DDR-Report-Generation-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Place input inspection documents in the input directory.

Run:

```bash
python main.py
```

Generated reports will be available in the output directory.

## Sample Output

The system automatically generates:

* Executive Summary
* Defect Observations
* Severity Classification
* Root Cause Analysis
* Corrective Actions
* Recommendations
* Client-Ready DDR Report

## Demo Video

Loom Demo:

https://www.loom.com/share/6055096cfb1e46aa9e731f41d4646794

## Business Impact

* Reduces manual reporting effort
* Improves report consistency
* Accelerates inspection workflows
* Enables scalable report generation
* Standardizes defect analysis and recommendations

## Future Enhancements

* Multi-document batch processing
* Web-based dashboard
* Report review workflow
* Advanced analytics
* Cloud deployment
* RAG-based knowledge integration

## Author

Prasad Kshirsagar

GitHub:
https://github.com/Prasad6145
