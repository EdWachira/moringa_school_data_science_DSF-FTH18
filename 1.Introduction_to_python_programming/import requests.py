"""import requests

# Define the URL of the text document
url = "https://w3.org"
url2 = "https://docs.google.com/document/d/1LDx3TAYeATLbyL-t1xnngy3KSSLvcpd5offvW_w7asQ/edit?tab=t.0#heading=h.ankxlwctjuxk"

# Send a GET request to the website
response = requests.get(url2)

# Check if the request was successful
if response.status_code == 200:
    # Print or process the plain text content
    text_content = response.text
    print(text_content[:500])  # Prints the first 500 characters
else:
    print(f"Failed to fetch document. Status code: {response.status_code}")"""



import requests

url = "https://example.com"
url2 = "https://docs.google.com/document/d/1LDx3TAYeATLbyL-t1xnngy3KSSLvcpd5offvW_w7asQ/edit?tab=t.0#heading=h.ankxlwctjuxk"

# Send a GET request to the URL
response = requests.get(url2)

# Optional: Raise an error if the download failed (e.g., 404 Not Found)
response.raise_for_status()

# Access the file contents as a plain string
file_content = response.text

print(file_content)