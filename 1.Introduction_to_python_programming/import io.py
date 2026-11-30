"""import io
import requests
from docx import Document

def read_web_docx(url):
    try:
        # 1. Fetch the document from the web
        response = requests.get(url)
        response.raise_for_status()  # Check for HTTP errors
        
        # 2. Convert the raw binary content into a file-like stream
        docx_file = io.BytesIO(response.content)
        
        # 3. Load the stream into python-docx
        doc = Document(docx_file)
        
        # 4. Extract and return text from paragraphs
        full_text = []
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():  # Skips empty lines
                full_text.append(paragraph.text)
                
        return "\n".join(full_text)
        
    except requests.exceptions.RequestException as e:
        return f"Failed to download the document: {e}"
    except Exception as e:
        return f"An error occurred while parsing the document: {e}"

# Example Usage
url = "https://docs.google.com/document/d/1LDx3TAYeATLbyL-t1xnngy3KSSLvcpd5offvW_w7asQ/edit?tab=t.0#heading=h.ankxlwctjuxk"
document_text = read_web_docx(url)
print(document_text)"""


"""import io
import requests
from docx import Document

def read_online_docx(url2):
    # 1. Fetch the document content from the URL
    response = requests.get(url)
    
    # Ensure the request was successful
    response.raise_for_status()
    
    # 2. Convert the raw binary content into a file-like stream object
    docx_stream = io.BytesIO(response.content)
    
    # 3. Load the stream into python-docx
    doc = Document(docx_stream)
    
    # 4. Extract text paragraph by paragraph
    full_text = []
    for paragraph in doc.paragraphs:
        full_text.append(paragraph.text)
        
    # Join paragraphs with newline breaks
    return '\n'.join(full_text)

# Example Usage:
url = "https://example.com"
url2 = "https://docs.google.com/document/d/1LDx3TAYeATLbyL-t1xnngy3KSSLvcpd5offvW_w7asQ/edit?tab=t.0#heading=h.ankxlwctjuxk"
try:
    text_content = read_online_docx(url2)
    print(text_content)
except Exception as e:
    print(f"An error occurred: {e}")"""

"""import io
import requests
from docx import Document

def debug_and_read_docx(url):
    # Send a request with a User-Agent to mimic a browser
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    response = requests.get(url, headers=headers, allow_redirects=True)
    response.raise_for_status()
    
    # DEBUG: Check what type of data the server actually sent
    content_type = response.headers.get('Content-Type', '').lower()
    print(f"Server reported Content-Type: {content_type}")
    
    # If the server sent HTML, it's likely a login page or an error page
    if "text/html" in content_type:
        print("\n[!] WARNING: The URL returned a webpage (HTML), not a Word document.")
        print("First 200 characters of response:")
        print(response.text[:200])
        return None

    # Try loading the document
    try:
        doc = Document(io.BytesIO(response.content))
        return '\n'.join([p.text for p in doc.paragraphs])
    except Exception as e:
        print(f"\n[!] Failed to parse as DOCX. Error: {e}")
        return None

# Test with your URL
url = "https://docs.google.com/document/d/1LDx3TAYeATLbyL-t1xnngy3KSSLvcpd5offvW_w7asQ/edit?tab=t.0#heading=h.ankxlwctjuxk"
text = debug_and_read_docx(url)
if text:
    print("\n--- Document Content Success ---")
    print(text[:500]) # Print first 500 characters"""


import requests
from bs4 import BeautifulSoup

# 1. Fetch the webpage content
url = "https://docs.google.com/document/d/1LDx3TAYeATLbyL-t1xnngy3KSSLvcpd5offvW_w7asQ/edit?tab=t.0#heading=h.ankxlwctjuxk"
response = requests.get(url)

# 2. Check if the request was successful
if response.status_code == 200:
    # 3. Parse the HTML content
    soup = BeautifulSoup(response.text, "html.parser")
    
    # 4. Extract and print only the text
    print(soup.get_text(strip=True))
else:
    print(f"Failed to retrieve the webpage. Status code: {response.status_code}")