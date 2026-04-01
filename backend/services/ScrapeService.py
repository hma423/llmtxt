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
from seleniumbase import SB
import time
import requests

from scrapy.http import HtmlResponse

import scrapy 
from scrapy.linkextractors import LinkExtractor
import undetected_chromedriver as uc

class Scraper():

  def __init__(self, url, max_urls):
    self.base_url = url
    print(self.base_url)
    self.domain = ""
    self.site_name = "" 
    self.summary = ""
    self.clean_url()
    self.link_extractor = LinkExtractor()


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
            return 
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


  def find_sitemap_urls(self):
          """Attempts to find and parse the XML sitemap using Trafilatura."""
          print(f"[*] Searching for sitemaps using Trafilatura for: {self.base_url}")
          try:
              # Trafilatura automatically checks robots.txt, standard paths, 
              # and handles gzipped or nested sitemap indexes.
              urls = sitemap_search(self.base_url)
              
              if urls:
                  # Make sure we only return actual links
                  clean_urls = [u for u in urls if isinstance(u, str) and u.startswith('http')]
                  print(f"[+] Extracted {len(clean_urls)} URLs from sitemap.")
                  return clean_urls
              else:
                  print("[-] No sitemap found or sitemap was empty.")
                  return []
          except Exception as e:
            print(f"[-] Trafilatura sitemap search failed: {e}")
            return []

  def scrape_through_browser(self, urls, output_filename="llm.txt"):
      # uc=True enables undetected-chromedriver to bypass Cloudflare
      with SB(uc=True, headless=True) as sb:
          with open(output_filename, "a", encoding="utf-8") as f:
              for url in urls:
                  try:
                      print(f"Scraping: {url}")
                      sb.open(url)
                      sb.sleep(4)                       
                      raw_title = sb.get_title()
                      title = raw_title.split('-')[0].strip()
                      try:
                          # Wait for the specific description element to ensure it's loaded
                          sb.wait_for_element('meta[name="description"]', timeout=5)
                          elements = sb.find_elements("a")
                          raw_links = [link.get_attribute("href") for link in elements if link.get_attribute("href")]
                          body_text = sb.get_attribute('meta[name="description"]', "content")
                          
                          # Fallback to the main content div if the meta tag is too brief
                          if len(body_text) < 50: 
                              # 'x-layout-main' or similar data attributes are common in their new UI
                              body_text = sb.get_text('div[data-track-load="description_content"]')
                              
                      except Exception as e:
                          print(f"Could not find exact text container, grabbing body text: {e}")
                          body_text = sb.get_text('body')


                      time.sleep(3)
                      
                  except Exception as e:
                      print(f"Failed to scrape {url}: {e}")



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

          f.write("\n")

      print(f"Generated {output_file}")
  
def main():
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    url = "https://leetcode.com/"
    s = Scraper()





if __name__ == "__main__":
    main()
