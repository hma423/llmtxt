#!/usr/bin/env python3
"""
Scrape a website using Trafilatura, extract metadata from all pages,
and generate an llm.txt file with the specified format.
"""

import json
import sys
import time
from urllib.parse import urljoin, urlparse

import trafilatura
from trafilatura import fetch_url, extract
from trafilatura.sitemaps import sitemap_search
from trafilatura.spider import focused_crawler
import trafilatura
from urllib.parse import urljoin, urlparse
from lxml import html

class Scraper():

  def __init__(self, url, max_urls):
    self.base_url = url
    print(self.base_url)
    self.domain = ""
    self.site_name = "" 
    self.summary = ""
    self.clean_url()

  #clean the url, ensure correct formatting
  def clean_url(self):
    if not self.base_url.startswith(('http://', 'https://')):
        self.base_url = 'https://' + self.base_url

  #get the site name and summary
  def get_site_name_and_summary(self, url):
      try: 
        downloaded = fetch_url(url)
        if not downloaded:
            self.site_name = "Unknown Site"
            self.summary = "No summary available."

        # Extract with metadata
        result = extract(downloaded, with_metadata=True, output_format='json')
        if result:
            data = json.loads(result)
            title = data.get('title', '')
            description = data.get('description', '')

            # If description is missing, use a snippet of the main text
            if not description and data.get('text'):
                text = data['text']
                description = text[:300] + ("..." if len(text) > 300 else "")
            self.site_name = title
            self.summary = description
        else:
            # Fallback: extract raw text and take first line as title
            text = extract(downloaded, include_comments=False, include_tables=False,
                          output_format='txt')
            if text:
                lines = text.splitlines()
                title = lines[0].strip() if lines else url
            else:
                title = url
            self.site_name = title
            self.summary = "No description available."
      except Exception as e:
          print("Ran into error in get_site_name_and_sumamry function: ", e)

  def generate_llmtxt(self, output_file="llm.txt"):
      """
      Write the llm.txt file according to the specified format.
      """
      print(self.site_name)
      self.get_site_name_and_summary(self.base_url)
      with open(output_file, 'w', encoding='utf-8') as f:
          # H1
          f.write(f"# {self.site_name}\n\n")

          # Blockquote summary
          f.write(f"> {self.summary}\n\n")

          # Optional detailed info (can be customised)
          f.write("This file lists all discovered pages with their titles and descriptions.\n\n")

          # File list section (H2)
          f.write("## Additional Pages\n\n")

          # Markdown list of hyperlinks with notes
          # for page in pages:
          #     title = page['title'].strip()
          #     if not title:
          #         title = "Untitled"
          #     desc = page['description'].strip()
          #     if not desc:
          #         desc = "No description available."
          #     # Format: [name](url): notes
          #     f.write(f"- [{title}]({page['url']}): {desc}\n")

          f.write("\n")

      print(f"Generated {output_file}")
