# LLM Powered File System Assistant

##  Overview

The **LLM Powered File System Assistant** is a Python-based application that integrates a Large Language Model (LLM) with structured file system tools. It enables intelligent interaction with resume files using natural language queries.

The system can read, search, and summarize resume files while automatically selecting the correct tool using LLM-based reasoning.

---

##  Features

*  Read resume files (TXT, PDF, DOCX)
*  List files in a directory with metadata
*  Search keywords in a single file
*  Search keywords across multiple files
*  Automatically generate and save summary files
*  LLM-based intelligent tool selection
*  Structured and extensible tool architecture

---

##  Project Structure

```
LLM Powered File System Assistant/
│
├── fs_tools.py                 # File system tool implementations
├── llm_file_assistant.py       # LLM integration and orchestration
├── test_tools.py               # Tool testing script
├── requirements.txt            # Dependencies
├── README.md                   # Documentation
│
├── resumes/                   # Sample resume files
│   ├── resume_john.txt
│   ├── resume_jane.txt
│   ├── resume_mike.txt
│   ├── resume_raj.txt
│   └── resume_sarah.txt
│
└── output/                    # Generated output files
    └── summary.txt
```

---

##  Setup Instructions

### 1. Install Python

Ensure Python 3.10 or above is installed.

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Set OpenAI API Key

#### Windows (PowerShell)

```powershell
$env:OPENAI_API_KEY="your_api_key_here"
```

#### macOS / Linux

```bash
export OPENAI_API_KEY="your_api_key_here"
```

---

### 4. Run the Application

```bash
py llm_file_assistant.py
```

---

##  Example Usage

###  List all resumes

```
List files in resumes folder
```

---

###  Search for Python experience

```
Find resumes mentioning Python experience
```

---

###  Read a resume file

```
Read the file resumes/resume_john.txt
```

---

###  Create a summary file

```
Create a summary file for resumes/resume_john.txt
```

 Output will be saved in:

```
output/summary.txt
```

---

##  How It Works

1. User enters a natural language query
2. LLM understands the intent
3. LLM selects the appropriate tool
4. Tool executes file system operation
5. Result is returned and formatted

For summary creation:

* File is read
* LLM generates summary
* Summary is written to output file automatically

---

##  Technologies Used

* Python
* OpenAI API (LLM)
* File handling (os, file I/O)
* Tool calling architecture

---

##  Key Concepts Demonstrated

* LLM function/tool calling
* Structured tool interfaces
* Multi-step workflow orchestration
* File system automation
* Prompt engineering

---

##  Demo

The demo includes:

* Tool invocation logs
* Multi-file search
* Automatic summary generation
* Output file creation

---

##  Future Enhancements

* Full PDF and DOCX parsing improvements
* Batch resume summarization
* Resume ranking based on skills
* Web-based user interface
* Semantic search using embeddings

---

##  Conclusion

This project demonstrates how LLMs can be combined with structured tools to build intelligent systems capable of automating real-world file operations such as reading, searching, and summarizing documents.

---


