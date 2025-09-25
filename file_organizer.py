import os
import shutil
import re
import requests
from pathlib import Path

class TaskAutomation:
    def __init__(self):
        self.supported_extensions = {
            'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
            'documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf'],
            'videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv'],
            'audio': ['.mp3', '.wav', '.flac', '.aac'],
            'archives': ['.zip', '.rar', '.7z', '.tar', '.gz']
        }
    
    def organize_files_by_type(self, source_folder):
        """Organize files in a folder by their file type."""
        source_path = Path(source_folder)

        if not source_path.exists():
            print(f"Source folder '{source_folder}' does not exist!")
            return

        if not source_path.is_dir():
            print(f"Source path '{source_folder}' is not a directory!")
            return
        
        files_moved = 0
        
        for file_path in source_path.iterdir():
            if file_path.is_file():
                file_extension = file_path.suffix.lower()
                
                # Determine the category
                category = None
                for cat, extensions in self.supported_extensions.items():
                    if file_extension in extensions:
                        category = cat
                        break
                
                if category:
                    target_folder = source_path / category
                    target_folder.mkdir(exist_ok=True)
                    
                    try:
                        shutil.move(str(file_path), str(target_folder / file_path.name))
                        print(f"Moved {file_path.name} to {category}/")
                        files_moved += 1
                    except Exception as e:
                        print(f"Error moving {file_path.name}: {e}")
        
        print(f"\nFile organization complete! {files_moved} files moved.")
    
    def extract_emails_from_file(self, input_file, output_file):
        """Extract email addresses from a text file."""
        input_path = Path(input_file)
        if not input_path.is_file():
            print(f"Input path '{input_file}' is not a file!")
            return

        output_path = Path(output_file)
        if output_path.is_dir():
            output_file = str(output_path / "extracted_emails.txt")

        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Email regex pattern
            email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
            emails = re.findall(email_pattern, content)
            
            # Remove duplicates and sort
            unique_emails = sorted(set(emails))
            
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("Extracted Email Addresses:\n")
                f.write("=" * 30 + "\n")
                for email in unique_emails:
                    f.write(email + "\n")
            
            print(f"Extracted {len(unique_emails)} unique email addresses to {output_file}")
            
        except FileNotFoundError:
            print(f"Input file '{input_file}' not found!")
        except Exception as e:
            print(f"Error processing file: {e}")
    
    def scrape_webpage_title(self, url, output_file="webpage_title.txt"):
        """Scrape the title of a webpage."""
        output_path = Path(output_file)
        if output_path.is_dir():
            output_file = str(output_path / "webpage_title.txt")

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            # Simple title extraction using regex
            title_pattern = r'<title[^>]*>([^<]+)</title>'
            match = re.search(title_pattern, response.text, re.IGNORECASE)
            
            if match:
                title = match.group(1).strip()
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(f"URL: {url}\n")
                    f.write(f"Title: {title}\n")
                print(f"Page title saved to {output_file}")
                return title
            else:
                print("Could not find title in the webpage")
                return None
                
        except requests.RequestException as e:
            print(f"Error accessing webpage: {e}")
            return None

def main():
    automation = TaskAutomation()
    
    print("=== Task Automation Tool ===")
    print("Choose an automation task:")
    print("1. Organize files by type")
    print("2. Extract emails from text file")
    print("3. Scrape webpage title")
    print("4. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            folder = input("Enter folder path to organize: ")
            automation.organize_files_by_type(folder)
        
        elif choice == '2':
            input_file = input("Enter input text file path: ")
            output_file = input("Enter output file path: ")
            automation.extract_emails_from_file(input_file, output_file)
        
        elif choice == '3':
            url = input("Enter webpage URL: ")
            output_file = input("Enter output file path (default: webpage_title.txt): ") or "webpage_title.txt"
            automation.scrape_webpage_title(url, output_file)
        
        elif choice == '4':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
