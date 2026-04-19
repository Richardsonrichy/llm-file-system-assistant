"""
llm_file_assistant.py

This module integrates OpenAI LLM with file system tools.

It:
- Interprets user queries
- Selects appropriate tools
- Executes file operations
- Returns structured responses

Supports intelligent tool calling and automation workflows.
"""

import os
import json
from openai import OpenAI

from fs_tools import (
    read_file,
    list_files,
    search_in_file,
    search_in_all_files,
    write_file
)

# -------------------------------
# API SETUP
# -------------------------------
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("Please set OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

# -------------------------------
# TOOL DEFINITIONS
# -------------------------------
tools = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a file",
            "parameters": {
                "type": "object",
                "properties": {"filepath": {"type": "string"}},
                "required": ["filepath"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List files in directory",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {"type": "string"},
                    "extension": {"type": "string"}
                },
                "required": ["directory"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_in_file",
            "description": "Search keyword in one file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "keyword": {"type": "string"}
                },
                "required": ["filepath", "keyword"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_in_all_files",
            "description": "Search keyword in all files in a folder",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {"type": "string"},
                    "keyword": {"type": "string"}
                },
                "required": ["directory", "keyword"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["filepath", "content"]
            }
        }
    }
]

# -------------------------------
# TOOL EXECUTION
# -------------------------------
def run_tool(tool_name, args):
    if tool_name == "read_file":
        return read_file(**args)

    elif tool_name == "list_files":
        return list_files(**args)

    elif tool_name == "search_in_file":
        return search_in_file(**args)

    elif tool_name == "search_in_all_files":
        return search_in_all_files(**args)

    elif tool_name == "write_file":
        return write_file(**args)

    return {"status": "error", "message": "Unknown tool"}


# -------------------------------
# SPECIAL HANDLER: SUMMARY TASK
# -------------------------------
def handle_summary_request(user_query):
    if "summary" in user_query.lower():
        # Extract filepath
        words = user_query.split()
        filepath = None

        for word in words:
            if "resumes/" in word:
                filepath = word.strip()

        if not filepath:
            return None

        # Step 1: read file
        data = read_file(filepath)

        if data["status"] != "success":
            return data

        content = data["content"]

        # Step 2: generate summary using LLM
        summary_response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "Summarize the following resume clearly."
                },
                {
                    "role": "user",
                    "content": content
                }
            ]
        )

        summary_text = summary_response.choices[0].message.content

        # Step 3: write summary file
        output_path = "output/summary.txt"
        write_result = write_file(output_path, summary_text)

        return {
            "status": "success",
            "message": f"Summary created at {output_path}",
            "summary": summary_text
        }

    return None


# -------------------------------
# MAIN ASSISTANT
# -------------------------------

def ask_assistant(user_query):

    """
    Processes user input using LLM and tool calling.

    Args:
        user_query (str): Natural language query

    Returns:
        str or dict: Assistant response
    """

    #  Handle summary directly
    summary_result = handle_summary_request(user_query)
    if summary_result:
        return summary_result

    messages = [
        {
            "role": "system",
            "content": (
                "You are a file system assistant.\n"
                "- Use read_file to read files\n"
                "- Use list_files to list files\n"
                "- Use search_in_file for one file\n"
                "- Use search_in_all_files for folders\n"
                "- Use write_file to create files\n"
                "Assume 'resumes' is a folder."
            )
        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    if message.tool_calls:
        tool_call = message.tool_calls[0]

        tool_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        print(f"\n[Tool Called: {tool_name}]")
        print(f"[Arguments: {args}]")

        result = run_tool(tool_name, args)

        print("\n[Tool Output]")
        print(result)

        second_response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                messages[0],
                messages[1],
                message,
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result)
                }
            ]
        )

        return second_response.choices[0].message.content

    return message.content


# -------------------------------
# CLI LOOP
# -------------------------------
if __name__ == "__main__":
    print("=== LLM File System Assistant ===")

    while True:
        query = input("\nAsk something (or type 'exit'): ")

        if query.lower() == "exit":
            break

        result = ask_assistant(query)

        print("\nAssistant Response:")
        print(result)