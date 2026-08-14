import asyncio
from typing import Dict, Any, List
import urllib.parse
import requests
from bs4 import BeautifulSoup

try:
    from playwright.async_api import async_playwright
    _PLAYWRIGHT_AVAILABLE = True
except ImportError:
    _PLAYWRIGHT_AVAILABLE = False
    async_playwright = None


class WebsiteAnalyzer:
    def __init__(self, max_pages: int = 10, timeout_ms: int = 15000):
        self.max_pages = max_pages
        self.timeout_ms = timeout_ms

    async def analyze(self, base_url: str) -> Dict[str, Any]:
        if not base_url.startswith("http"):
            base_url = "https://" + base_url

        visited = set()
        to_visit = [base_url]
        pages_data = []

        signals = {
            "has_contact_form": False,
            "has_booking_system": False,
            "has_chat_widget": False,
            "emails": set(),
            "social_links": set(),
        }

        if _PLAYWRIGHT_AVAILABLE:
            try:
                async with async_playwright() as p:
                    browser = await p.chromium.launch(headless=True)
                    context = await browser.new_context(
                        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                    )

                    while to_visit and len(visited) < self.max_pages:
                        current_url = to_visit.pop(0)
                        if current_url in visited:
                            continue

                        visited.add(current_url)
                        page = await context.new_page()

                        try:
                            await page.goto(current_url, timeout=self.timeout_ms, wait_until="domcontentloaded")
                            await page.wait_for_timeout(2000)

                            content = await page.content()
                            soup = BeautifulSoup(content, 'html.parser')

                            title = await page.title()
                            text_content = soup.get_text(separator=' ', strip=True)

                            base_domain = urllib.parse.urlparse(base_url).netloc
                            for a in soup.find_all('a', href=True):
                                href = a['href']
                                full_url = urllib.parse.urljoin(current_url, href)
                                parsed_url = urllib.parse.urlparse(full_url)

                                if parsed_url.netloc == base_domain and parsed_url.scheme in ['http', 'https']:
                                    url_no_frag = full_url.split('#')[0]
                                    if not any(url_no_frag.endswith(ext) for ext in ['.pdf', '.jpg', '.png', '.css', '.js']):
                                        if url_no_frag not in visited and url_no_frag not in to_visit:
                                            to_visit.append(url_no_frag)

                                if 'mailto:' in href:
                                    signals["emails"].add(href.replace('mailto:', ''))
                                if 'calendly.com' in href or 'booking' in href.lower() or 'appointments' in href.lower():
                                    signals["has_booking_system"] = True
                                if any(domain in href for domain in ['facebook.com', 'instagram.com', 'twitter.com', 'linkedin.com']):
                                    signals["social_links"].add(full_url)

                            if soup.find('form'):
                                if 'contact' in str(soup.find('form')).lower() or 'message' in str(soup.find('form')).lower():
                                    signals["has_contact_form"] = True

                            page_text_lower = content.lower()
                            if 'intercom' in page_text_lower or 'drift' in page_text_lower or 'chat-widget' in page_text_lower or 'tawk.to' in page_text_lower:
                                signals["has_chat_widget"] = True

                            pages_data.append({
                                "url": current_url,
                                "title": title,
                                "text": text_content[:5000]
                            })

                        except Exception as e:
                            print(f"Error crawling {current_url}: {e}")
                        finally:
                            await page.close()

                    await browser.close()

            except Exception as e:
                print(f"Playwright error on {base_url}: {e}")

        if not pages_data:
            try:
                pages_data, signals = self._fetch_with_requests(base_url, signals)
            except Exception as e:
                print(f"Requests fallback failed for {base_url}: {e}")

        quality_score = 40
        if signals["has_contact_form"]: quality_score += 15
        if signals["has_booking_system"]: quality_score += 25
        if len(pages_data) > 1: quality_score += 10
        if signals["social_links"]: quality_score += 10

        return {
            "analyzed_url": base_url,
            "pages_crawled": len(pages_data),
            "pages_data": pages_data,
            "signals": {
                "has_contact_form": signals["has_contact_form"],
                "has_booking_system": signals["has_booking_system"],
                "has_chat_widget": signals["has_chat_widget"],
                "emails": list(signals["emails"]),
                "social_links": list(signals["social_links"]),
            },
            "quality_score": min(quality_score, 100)
        }

    def _fetch_with_requests(self, base_url: str, signals: Dict[str, Any]) -> tuple:
        pages_data = []
        visited = set()
        to_visit = [base_url]
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

        while to_visit and len(visited) < self.max_pages:
            current_url = to_visit.pop(0)
            if current_url in visited:
                continue
            visited.add(current_url)

            try:
                response = requests.get(current_url, headers=headers, timeout=15)
                response.raise_for_status()
                soup = BeautifulSoup(response.text, 'html.parser')
                title = soup.title.string.strip() if soup.title and soup.title.string else ""

                base_domain = urllib.parse.urlparse(base_url).netloc
                for a in soup.find_all('a', href=True):
                    href = a['href']
                    full_url = urllib.parse.urljoin(current_url, href)
                    parsed_url = urllib.parse.urlparse(full_url)
                    if parsed_url.netloc == base_domain and parsed_url.scheme in ['http', 'https']:
                        url_no_frag = full_url.split('#')[0]
                        if not any(url_no_frag.endswith(ext) for ext in ['.pdf', '.jpg', '.png', '.css', '.js']):
                            if url_no_frag not in visited and url_no_frag not in to_visit:
                                to_visit.append(url_no_frag)
                    if 'mailto:' in href:
                        signals["emails"].add(href.replace('mailto:', ''))
                    if 'calendly.com' in href or 'booking' in href.lower() or 'appointments' in href.lower():
                        signals["has_booking_system"] = True
                    if any(domain in href for domain in ['facebook.com', 'instagram.com', 'twitter.com', 'linkedin.com']):
                        signals["social_links"].add(full_url)

                if soup.find('form'):
                    if 'contact' in str(soup.find('form')).lower() or 'message' in str(soup.find('form')).lower():
                        signals["has_contact_form"] = True

                page_text_lower = response.text.lower()
                if 'intercom' in page_text_lower or 'drift' in page_text_lower or 'tawk.to' in page_text_lower:
                    signals["has_chat_widget"] = True

                pages_data.append({
                    "url": current_url,
                    "title": title,
                    "text": soup.get_text(separator=' ', strip=True)[:5000]
                })
            except Exception as e:
                print(f"Requests error fetching {current_url}: {e}")

        return pages_data, signals