
import asyncio
from playwright.async_api import async_playwright

URL = "https://roliascan.com/manga/healing-at-the-academy-convenience-store/"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        print("Opening RoliaScan...")

        await page.goto(URL, wait_until="domcontentloaded")
        await page.wait_for_timeout(8000)

        links = await page.locator("a").evaluate_all("""
            elements => elements.map(a => ({
                text: a.innerText.trim(),
                href: a.href
            })).filter(a =>
                a.text || a.href.toLowerCase().includes("chapter")
            )
        """)

        print("\\nFound links:")

        for link in links:
            if "chapter" in link["text"].lower() or "chapter" in link["href"].lower():
                print(link["text"], "->", link["href"])

        await browser.close()

asyncio.run(main())
