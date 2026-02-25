import re
from bs4 import BeautifulSoup

def delete_html_tags(html_file, result_file='cleaned.txt'):

    with open(html_file, 'r', encoding='utf-8') as file:
        html = file.read()
    soup = BeautifulSoup(html, 'html.parser')
    clean_text = soup.get_text()
    with open(result_file, 'w', encoding='utf-8') as file:
        file.write(clean_text)

delete_html_tags('draft.html')