import asyncio
import os
import re

from markdownify import markdownify as md
from playwright.async_api import async_playwright

# Base configuration
BASE_URL = "https://vtm.paradoxwikis.com/"
START_URL = "https://vtm.paradoxwikis.com/Special:AllPages"
DATA_DIR = "data/md"

# Categories mapping for organization
CATEGORY_MAP = {
    "Clan": "Clans",
    "Discipline": "Disciplines",
    "Ritual": "Disciplines/Rituals",
    "Formula": "Disciplines/Thin-Blood_Alchemy",
    "Loresheet": "Lore/Loresheets",
    "Vampire:": "Core",
    "Coterie": "Mechanics/Coteries",
    "Predator": "Mechanics/Predator_Types",
}


async def get_all_page_links(browser):
    """
    Crawls Special:AllPages to find every page link on the wiki by following pagination
    """
    page = await browser.new_page()
    current_url = START_URL
    all_links = []

    print("Discovering all pages via Special:AllPages pagination...")

    while current_url:
        print(f"Scanning page list: {current_url}")
        try:
            await page.goto(current_url, wait_until="networkidle")
            await page.wait_for_selector(".mw-allpages-body", timeout=15000)

            # 1. Collect links from the current page
            link_mapper = (
                "elements => elements.map(e => "
                "({ title: e.innerText, href: e.getAttribute('href') }))"
            )
            links = await page.eval_on_selector_all(".mw-allpages-body a", link_mapper)

            for link in links:
                href = link["href"]
                title = link["title"]
                # Skip special, category, talk, and main pages
                if (
                    href.startswith("/")
                    and not any(x in href for x in [":", "Main_Page"])
                    or "Vampire:" in title
                ):
                    all_links.append({"title": title, "path": href.lstrip("/")})

            # 2. Look for "Next page" link
            next_page_link = await page.query_selector(".mw-allpages-nav a:has-text('Next page')")
            if next_page_link:
                next_href = await next_page_link.get_attribute("href")
                # Fix encoded ampersands and construct full URL
                current_url = f"https://vtm.paradoxwikis.com{next_href.replace('&amp;', '&')}"
            else:
                current_url = None  # End of list

        except Exception as e:
            print(f"Error during discovery at {current_url}: {e}")
            break

    await page.close()

    # Deduplicate based on path
    unique_links = {link["path"]: link for link in all_links}.values()
    print(f"Total unique pages discovered: {len(unique_links)}")
    return list(unique_links)


def get_target_dir(title, path):
    for key, folder in CATEGORY_MAP.items():
        if key in title or key in path:
            return os.path.join(DATA_DIR, folder)
    return os.path.join(DATA_DIR, "General")


async def fetch_and_save_page(browser, page_info, semaphore):
    title = page_info["title"]
    path = page_info["path"]
    target_dir = get_target_dir(title, path)

    # Safe filename - handle special characters that Windows/Linux might not like
    safe_title = re.sub(r'[\\/*?:"<>|]', "_", title).strip().replace(" ", "_")
    # Also handle some non-standard characters from titles like "Clπs" or "FΘlicien"
    safe_title = "".join([c if ord(c) < 128 else "_" for c in safe_title])
    file_path = os.path.join(target_dir, f"{safe_title}.md")

    # SKIP IF EXISTS (IMPORTANT for resuming)
    if os.path.exists(file_path):
        return

    async with semaphore:
        page = await browser.new_page()
        url = f"{BASE_URL}{path}"
        try:
            print(f"Downloading: {title}")
            await page.goto(url, wait_until="networkidle")
            await page.wait_for_selector("#mw-content-text", timeout=15000)

            # Get content and metadata
            categories = await page.eval_on_selector_all(
                "#mw-normal-catlinks ul li a",
                "elements => elements.map(e => e.innerText)",
            )
            content_html = await page.inner_html("#mw-content-text")

            # Convert to Markdown
            markdown_text = md(content_html, heading_style="ATX", bullets="-")

            os.makedirs(target_dir, exist_ok=True)
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(f"---\ntitle: {title}\nsource: {url}\ncategories: {categories}\n---\n\n")
                f.write(f"# {title}\n\n")
                f.write(markdown_text)

        except Exception as e:
            print(f"Error downloading {title}: {e}")
        finally:
            await page.close()
            await asyncio.sleep(0.5)  # Small polite delay


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # 1. Discover ALL pages
        all_pages = await get_all_page_links(browser)

        if not all_pages:
            print("No pages found.")
            await browser.close()
            return

        # 2. Process pages with concurrency control
        semaphore = asyncio.Semaphore(3)
        tasks = [fetch_and_save_page(browser, p_info, semaphore) for p_info in all_pages]

        print(f"Starting/Resuming download of {len(all_pages)} total pages...")
        await asyncio.gather(*tasks)

        await browser.close()
        print("Everything is up to date!")


if __name__ == "__main__":
    asyncio.run(main())
