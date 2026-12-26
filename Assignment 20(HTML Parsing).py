#pip  install beautifulsoup4
from bs4 import BeautifulSoup

# Read the HTML file
with open("sample.html", "r", encoding="utf-8") as file:
    html_content = file.read()

# Parse the HTML content with BeautifulSoup
soup = BeautifulSoup(html_content, "html.parser")

# Extract and print the title
title = soup.title.string
print(f"Title: {title}")

# Extract and print the heading
heading = soup.h1.string
print(f"Heading: {heading}")

# Extract and print all paragraphs
paragraphs = soup.find_all("p")

for i, paragraph in enumerate(paragraphs, 1):
    print(f"Paragraph {i}: {paragraph.get_text(strip=True)}")