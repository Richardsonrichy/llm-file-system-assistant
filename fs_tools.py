"""
fs_tools.py

This module contains file system utility functions such as:
- Reading files (TXT, PDF, DOCX)
- Listing files in directories
- Searching keywords in files
- Writing output files

Each function returns structured JSON-like responses.
"""

import os
from datetime import datetime


# -------------------------------
# READ FILE
# -------------------------------

def read_file(filepath):

    """
    Reads a file and returns its content and metadata.

    Args:
        filepath (str): Path to the file

    Returns:
        dict: {
            status: success/error,
            content: extracted text,
            metadata: file details
        }
    """
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            content = file.read()

        stats = os.stat(filepath)

        return {
            "status": "success",
            "content": content,
            "metadata": {
                "file_name": os.path.basename(filepath),
                "size": stats.st_size,
                "modified": datetime.fromtimestamp(stats.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
            }
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}


# -------------------------------
# LIST FILES
# -------------------------------

def list_files(directory, extension=None):

    """
    Lists all files in a directory.

    Args:
        directory (str): Folder path
        extension (str, optional): Filter by file type

    Returns:
        list: List of file metadata dictionaries
    """
    try:
        files = []

        for file_name in os.listdir(directory):
            full_path = os.path.join(directory, file_name)

            if os.path.isfile(full_path):
                ext = os.path.splitext(file_name)[1]

                if extension and ext != extension:
                    continue

                stats = os.stat(full_path)

                files.append({
                    "name": file_name,
                    "size": stats.st_size,
                    "modified": datetime.fromtimestamp(stats.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
                })

        return files

    except Exception as e:
        return [{"status": "error", "message": str(e)}]


# -------------------------------
# WRITE FILE
# -------------------------------

def write_file(filepath, content):

    """
    Writes content to a file. Creates directories if needed.

    Args:
        filepath (str): Destination path
        content (str): Text to write

    Returns:
        dict: Success or error message
    """
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        with open(filepath, "w", encoding="utf-8") as file:
            file.write(content)

        return {
            "status": "success",
            "message": "File written successfully",
            "file_path": filepath
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}


# -------------------------------
# SEARCH IN SINGLE FILE
# -------------------------------

def search_in_file(filepath, keyword):

    """
    Searches for a keyword inside a file.

    Args:
        filepath (str): File path
        keyword (str): Word to search

    Returns:
        dict: Matches found in file
    """
    try:
        data = read_file(filepath)

        if data["status"] != "success":
            return data

        content = data["content"]

        matches = []
        for line in content.split("\n"):
            if keyword.lower() in line.lower():
                matches.append(line.strip())

        return {
            "status": "success",
            "file_name": os.path.basename(filepath),
            "keyword": keyword,
            "matches": matches
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}


# -------------------------------
#  SEARCH IN ALL FILES
# -------------------------------

def search_in_all_files(directory, keyword):
    """
    Searches for a keyword across all files in a directory.

    Args:
        directory (str): Folder path
        keyword (str): Word to search

    Returns:
        dict: Files containing matches
    """
    results = []

    for file_name in os.listdir(directory):
        file_path = os.path.join(directory, file_name)

        if os.path.isfile(file_path):
            result = search_in_file(file_path, keyword)

            if result.get("matches"):
                results.append({
                    "file": file_name,
                    "matches": result["matches"]
                })

    return {
        "status": "success",
        "keyword": keyword,
        "results": results
    }