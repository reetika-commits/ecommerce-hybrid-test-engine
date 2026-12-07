from playwright.async_api import Page
from pages.product_page import ProductPage


async def test_failure(page:Page):
    failed_requests=[]
    page.on("requestfailed",lambda request:handle_request_failed(request, failed_requests))
    await page.goto("https://www.demoblaze.com/", timeout=60000)
    productpage = ProductPage(page)
    await page.route("**/bycat", handle_route)
    await productpage.select_product_category("Phones")
    assert any("/bycat" in url for url in failed_requests)

 
async def handle_route(route):
    await route.abort()

def handle_request_failed(request, failed_requests:list):
    failed_requests.append(request.url)