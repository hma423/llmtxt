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
import io 

from scrapy.http import HtmlResponse

import scrapy 
from scrapy.linkextractors import LinkExtractor
from scrapy.http import TextResponse
from collections import defaultdict
class Scraper():

  def __init__(self, url, max_urls):
    self.base_url = str(url)
    print(self.base_url)
    self.domain = ""

    self.clean_url()
    self.link_extractor = LinkExtractor()
    self.url_hash = defaultdict(lambda : defaultdict(str))
    self.sections = defaultdict(list)

  #clean the url, ensure correct formatting
  def clean_url(self):
    if not self.base_url.startswith(('http://', 'https://')):
        self.base_url = 'https://' + self.base_url

  #get the site name and summary
  def get_site_name_and_summary(self, url):
      try: 
        downloaded = fetch_url(url)
        if not downloaded:
            self.url_hash[url]["title"] = "Unknown Site"
            self.url_hash[url]["summary"] = "No summary available."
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
            self.url_hash[url]["title"] = title
            self.url_hash[url]["description"] = description
        else:
            # Fallback: extract raw text and take first line as title
            text = extract(downloaded, include_comments=False, include_tables=False,
                          output_format='txt')
            if text:
                lines = text.splitlines()
                title = lines[0].strip() if lines else url
            else:
                title = url
            self.url_hash[url]["title"] = title
            self.url_hash[url]["description"] = description
      except Exception as e:
          print("Ran into error in get_site_name_and_sumamry function: ", e)

  def generate_llmtxt(self, output_filename="llm.txt"):
      with SB(uc=True, headless=True) as sb:
          try:
            yield (f"# {self.base_url}\n\n")
            sb.open(self.base_url)
            sb.sleep(4)                       
            raw_title = sb.get_title()
            title = raw_title.split('-')[0].strip()
            if not title:
                self.url_hash[self.base_url]["title"] = "Unknown Site"
            else:
                self.url_hash[self.base_url]["title"] = title
            yield (f"> {self.url_hash[self.base_url]["title"]}\n")
            if sb.is_element_present('meta[name="description"]'):
                description = sb.get_attribute('meta[name="description"]', 'content').strip()

            if description:
                self.url_hash[self.base_url]["description"] = description
            else:
                # Rule 2: Fallback to raw text
                raw_text = sb.get_text("body")
                # Clean up the text (removes massive gaps of newlines/tabs)
                clean_text = " ".join(raw_text.split()) 
                
                if clean_text:
                    # Take the first 300 characters
                    self.url_hash[self.base_url]["description"] = clean_text[:300]
                else:
                    # Rule 3: No description found at all
                    self.url_hash[self.base_url]["description"] = "No description"

            # Blockquote summary
            yield (f"> {self.url_hash[self.base_url]["title"]}  {self.url_hash[self.base_url]["summary"]}   {self.url_hash[self.base_url]["description"]}\n\n")
            # Optional detailed info (can be customised)
            yield ("This file lists all discovered pages with their titles and descriptions.\n\n")

            # File list section (H2)
            yield ("\n")
            print("starting to find hte links")
            page_source = sb.get_page_source()
            current_url = sb.get_current_url()
            try:
                # Wait for the specific description element to ensure it's loaded
                sb.wait_for_element('meta[name="description"]', timeout=5)
                elements = sb.find_elements("a")
                raw_links = [link.get_attribute("href") for link in elements if link.get_attribute("href")]
                body_text = sb.get_attribute('meta[name="description"]', "content")
                base_domain = urlparse(self.base_url).netloc
                response = TextResponse(
                  url=current_url, 
                  body=page_source, 
                  encoding='utf-8'
                )
                
                print("links that scrapyp got!\n")
                links = self.link_extractor.extract_links(response)
                for link in links:
                  # self.get_site_name_and_summary(url.url)
                  parsed = urlparse(link.url)
                  # Determine if it's an internal or external link
                  is_internal = (parsed.netloc == base_domain or not parsed.netloc)
                  clean_path = parsed.path.lower().rstrip('/')
                  if is_internal:
                      # Group by the first folder in the path
                      parts = [p for p in parsed.path.split('/') if p]
                      section_name = parts[0].capitalize() if parts else "Main"
                  else:
                      # Everything else goes to the "Optional" section
                      section_name = "Optional"

                  self.sections[section_name].append({
                      "title": link.text.strip() or "Link",
                      "url": link.url,
                      "details": parsed.path if is_internal else "External Resource"
                  })
                for section, pages in self.sections.items():
                        if section == "Optional":
                            continue
                        yield f"## {section}\n\n"
                        for page in pages:
                            yield f"- [{page['title']}]({page['url']}): {page['details']}\n"
                        yield "\n"
                if self.sections["Optional"]:
                  yield f"## Optional\n\n"
                for page in self.sections["Optional"]:
                  yield f"- [{page['title']}]({page['url']})\n"
                yield "\n"
                    

                # Fallback to the main content div if the meta tag is too brief
                # if len(body_text) < 50: 
                #     # 'x-layout-main' or similar data attributes are common in their new UI
                #     body_text = sb.get_text('div[data-track-load="description_content"]')
                    
            except Exception as e:
                print(f"Could not find exact text container, grabbing body text: {e}")
                body_text = sb.get_text('body')


            time.sleep(3)
            print("finished!")
          except Exception as e:
              print(f"Failed to scrape {self.base_url}: {e}")



def main():
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    url = "https://www.tryprofound.com/"
    s = Scraper(url, 100)
    s.scrape_through_browser()



def generate_llmtxt(url):
  print("this is the url we are getting!")
  s = Scraper(url,100) 
  return s.generate_llmtxt()


