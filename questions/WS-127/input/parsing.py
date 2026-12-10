# -*- coding: utf-8 -*-
"""HTML解析：beautifulsoup4"""
from bs4 import BeautifulSoup

html = "<html><body><h1>Hello</h1></body></html>"
soup = BeautifulSoup(html, "html.parser")
print("beautifulsoup title:", soup.h1.text)