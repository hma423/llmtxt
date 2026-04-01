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
  def find_urls(self):
      
      pass 



  def scrape_leetcode_to_llm_txt(self, urls, output_filename="llm.txt"):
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


          

# def discover_urls(base_url, max_urls=500):
#     """
#     Discover URLs of the site.
#     First tries to fetch from sitemap, then falls back to crawling.
#     Returns a list of absolute URLs.
#     """
#     # Try sitemap first
#     try:
#         urls = sitemap_search(base_url)
#         if urls:
#             print(f"Found {len(urls)} URLs via sitemap.")
#             # Limit to reasonable number
#             return urls[:max_urls]
#     except Exception as e:
#         print(f"Sitemap search failed: {e}")

#     # Fallback: crawl using Trafilatura's built-in crawler
#     print("No sitemap found (or error), falling back to crawling...")
#     try:
#         # The crawl function respects robots.txt and includes polite delays.
#         crawled = focused_crawler(base_url, max_seen_urls=max_urls)
#         urls = list(crawled.keys())
#         print(f"Crawled {len(urls)} URLs.")
#         return urls
#     except Exception as e:
#         print(f"Crawling failed: {e}")
#         return []


# def process_urls(urls, base_url, delay=1):
#     """
#     For each URL, download the page and extract metadata.
#     Returns a list of dicts with 'url', 'title', 'description'.
#     """
#     # Robots.txt parser for the domain
#     rp = get_robots_parser(base_url)
#     user_agent = "TrafilaturaBot"

#     results = []
#     for i, url in enumerate(urls):
#         # Check robots.txt


#         print(f"Processing {i+1}/{len(urls)}: {url}")
#         downloaded = fetch_url(url)
#         if not downloaded:
#             print(f"  Failed to fetch")
#             continue

#         result = extract(downloaded, with_metadata=True, output_format='json')
#         if result:
#             data = json.loads(result)
#             results.append({
#                 'url': url,
#                 'title': data.get('title', 'Untitled'),
#                 'description': data.get('description', 'No description available.')
#             })
#         else:
#             # Fallback: use an empty entry (but we still include the URL)
#             results.append({
#                 'url': url,
#                 'title': 'Untitled',
#                 'description': 'No description available.'
#             })
#         time.sleep(delay)

#     return results




# def extract_urls(base_url):
#     # Download page
#     downloaded = trafilatura.fetch_url(base_url)
#     if not downloaded:
#         print("Failed to fetch URL")
#         return []

#     # Parse HTML
#     tree = html.fromstring(downloaded)
#     base_root_domain = get_root_domain(urlparse(base_url).netloc)
#     # Extract links
#     links = set()
#     for element, attribute, link, pos in tree.iterlinks():
#         if attribute == "href" and link:
#             absolute_url = urljoin(base_url, link)

#             # Optional: filter only http(s)
#             parsed = urlparse(absolute_url)
#             if parsed.scheme in ("http", "https"):
#                 links.add(absolute_url)

#     return sorted(links)

def main():
    

    # if len(sys.argv) < 2:
    #     print("Usage: python trafilatura_crawler.py <url> [max_pages]")
    #     sys.exit(1)

    # base_url = sys.argv[1]
    # urls = extract_urls(base_url)
    # print(urls[:5])

    # max_pages = int(sys.argv[2]) if len(sys.argv) > 2 else 500

    # print(f"Processing site: {base_url}")
    # print(f"Maximum pages: {max_pages}")

    # # Step 1: get site name and summary from the main page
    # site_name, summary = get_site_name_and_summary(base_url)
    # print(f"Site name: {site_name}")
    # print(f"Summary: {summary[:150]}...")

    # # Step 2: discover all pages
    # urls = discover_urls(base_url, max_urls=max_pages)
    # if not urls:
    #     print("No URLs found. Exiting.")
    #     return

    # # Step 3: extract metadata from each page
    # pages = process_urls(urls, base_url, delay=1)
    # print(f"Successfully processed {len(pages)} pages.")

    # # Step 4: generate llm.txt
    # generate_llm_txt(site_name, summary, pages)

    # scraper = Scraper(sys.argv[1], sys.argv[2])
    # scraper.generate_llmtxt(); 
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }



    # my_headers = {
    #     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    #     "Accept": "text/html,application/xhtml+xml",
    # }

    # response = requests.get('https://leetcode.com/', headers=my_headers)    
    # print(response)
    # # Create a Scrapy response object
    # scrapy_response = HtmlResponse(url=response.url, body=response.text, encoding='utf-8')
    # extractor = LinkExtractor()
    # links = extractor.extract_links(scrapy_response)
    # print("links: ", links)
    # for link in links:
    #     print(link.url)
    # page = browser.new_page()

    # url = "https://www.tryprofound.com/"
    # page.goto(url)

    # # Wait 15 seconds for JavaScript to render (same as implicit wait)
    # page.wait_for_timeout(15000)   # or use page.wait_for_selector() for a specific element

    # # Get the fully rendered HTML
    # html_content = page.content()
    # tree = html.fromstring(html_content)
    # print("title:", tree.findtext(".//title"))

    # # Alternatively, Playwright can get the title directly:
    # # print("title:", page.title())

    # browser.close()

if __name__ == "__main__":
    main()
