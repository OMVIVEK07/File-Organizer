# CodeAlpha Task Automation Tool

A Python automation tool for common file and web tasks, built for the CodeAlpha internship program.

## Description
This tool provides three automation utilities to handle repetitive tasks:
1. File organization by type
2. Email extraction from text files
3. Webpage title scraping

## Features

### 1. File Organization
- Automatically organize files by extension into folders
- Supports images, documents, videos, audio, and archives
- Creates folders dynamically based on file types

### 2. Email Extraction
- Extract email addresses from text files using regex
- Remove duplicate emails
- Save results to a new text file

### 3. Webpage Title Scraping
- Scrape webpage titles from any URL
- Save results to a text file
- Error handling for invalid URLs

## How to Run
1. Navigate to the project directory
2. Run the automation tool:
   ```bash
   python file_organizer.py
   ```

## Usage
Choose from the interactive menu:
1. **Organize files**: Specify a folder path to organize
2. **Extract emails**: Provide input text file and output file path
3. **Scrape webpage**: Enter URL and optional output file path
4. **Exit**: Close the application

## Supported File Types

### Images
.jpg, .jpeg, .png, .gif, .bmp, .svg

### Documents
.pdf, .doc, .docx, .txt, .rtf

### Videos
.mp4, .avi, .mkv, .mov, .wmv

### Audio
.mp3, .wav, .flac, .aac

### Archives
.zip, .rar, .7z, .tar, .gz

## Technologies Used
- Python 3.x
- os and shutil modules
- Regular expressions (re)
- requests library
- pathlib for file operations

## Output Files
- Organized folder structure
- `emails_extracted.txt`: Extracted email addresses
- `webpage_title.txt`: Scraped webpage title

## Author
CodeAlpha Internship Program
