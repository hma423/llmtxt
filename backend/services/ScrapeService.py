import json
import logging
import os
import time
from urllib.parse import urljoin, urlparse
from trafilatura import fetch_url, extract
from lxml import html
from seleniumbase import SB
from scrapy.linkextractors import LinkExtractor
from scrapy.http import TextResponse
from collections import defaultdict
import google.generativeai as genai
from dotenv import load_dotenv, find_dotenv

logger = logging.getLogger(__name__)


load_dotenv(find_dotenv())
class Scraper():
  def __init__(self, url, max_urls, ai_assisted=False):
    self.base_url = str(url)
    self.domain = ""
    self.ai_assisted = ai_assisted

    self.clean_url()
    self.base_url = self.normalize_url(self.base_url)
    self.link_extractor = LinkExtractor()
    self.url_hash = defaultdict(lambda : defaultdict(str))
    self.sections = defaultdict(list)

  def normalize_url(self, url: str) -> str:
    parsed = urlparse(url)
    path = parsed.path.rstrip('/')
    normalized = parsed._replace(path=path, fragment='')
    return normalized.geturl()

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
            self.url_hash[url]["description"] = ""
      except Exception as e:
          logger.error("Error in get_site_name_and_summary: %s", e)

  def generate_ai_descriptions(self, url_list: list[str]) -> dict[str, str]:
    """Batch all URLs into a single Gemini call for token-efficient description generation."""
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if not api_key or not url_list:
      logger.warning("No API key or URL list provided")
      return {}

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash-lite")

    numbered_urls = "\n".join(f"{i+1}. {url}" for i, url in enumerate(url_list))
    prompt = (
        "You are a concise technical summarizer. For each numbered URL below, "
        "write a summary of what the page is about in 10-15 words max.\n\n"
        "Return ONLY valid JSON: an object mapping each URL (as the key) to its summary (as the value). "
        "Do not include markdown fences, comments, or any text outside the JSON object.\n\n"
        f"URLs:\n{numbered_urls}"
    )

    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        if text.startswith("```"):
            text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
        descriptions = json.loads(text)
        return {url: desc for url, desc in descriptions.items() if isinstance(desc, str)}
    except Exception as e:
        logger.error("Gemini batch description failed: %s", e)
        return {}

  def generate_llmtxt(self):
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
            description = ""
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
            yield (f" {self.url_hash[self.base_url]["description"]}\n\n")

            # File list section (H2)
            yield ("\n")
            logger.info("Starting link extraction")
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
                
                logger.info("Extracted links via scrapy")
                links = self.link_extractor.extract_links(response)
                seen_urls = {self.normalize_url(self.base_url)}

                deduplicated_links = []
                for link in links[:20]:
                  normalized = self.normalize_url(link.url)
                  if normalized in seen_urls:
                      continue
                  seen_urls.add(normalized)
                  deduplicated_links.append((link, normalized))

                ai_descriptions = {}
                if self.ai_assisted and deduplicated_links:
                    url_list = [normalized for _, normalized in deduplicated_links]
                    ai_descriptions = self.generate_ai_descriptions(url_list)

                for link, normalized in deduplicated_links:
                  parsed = urlparse(normalized)
                  logger.debug("Processing link: %s", parsed.geturl())

                  is_internal = (parsed.netloc == base_domain or not parsed.netloc)
                  
                  if is_internal:
                      parts = [p for p in parsed.path.split('/') if p]
                      section_name = parts[0].capitalize() if parts else "Main"
                  else:
                      section_name = "Optional"

                  description = ai_descriptions.get(normalized, parsed.path if is_internal else "External Resource")

                  self.sections[section_name].append({
                      "title": link.text.strip() or "Link",
                      "url": normalized,
                      "details": description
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
            except Exception as e:
                logger.error("Could not extract links: %s", e)
                yield f"\n\n> Could not extract links from this page.\n"

            time.sleep(3)
            logger.info("Finished scraping %s", self.base_url)
          except Exception as e:
              logger.error("Failed to scrape %s: %s", self.base_url, e)
              yield f"\n\n> Error: Failed to scrape {self.base_url}. Please check the URL and try again.\n"

def generate_llmtxt(url, ai_assisted=False):
  logger.info("Generating llm.txt for %s (ai_assisted=%s)", url, ai_assisted)
  s = Scraper(url, 100, ai_assisted=ai_assisted) 
  return s.generate_llmtxt()


