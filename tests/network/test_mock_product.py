from playwright.async_api import Page, expect
from pages.product_page import ProductPage
from utilities.logger import get_logger
import json

logger=get_logger(__name__)
mock_product={'cat': 'phone',
              'desc': 'This is a mocked product',
              'id': 999, 
              'img': 'tests/img/mock_img.jpeg', 
              'price': 999.0, 
              'title': 'Mock iPhone'}

mock_response={'Items':[mock_product]}

async def test_mock_category_response(page:Page):
    logger.info("Test Starting")
    failed_requests=[]
    page.on("requestfailed",lambda request:handle_request_failed(request, failed_requests))
    await page.goto("https://www.demoblaze.com/", timeout=60000)
    productpage = ProductPage(page)
    await page.route("**/bycat", handle_route)
    async with page.expect_response("**/bycat") as response_info:
        await productpage.select_product_category("Phones")

    response= await response_info.value

    await expect(
    page.get_by_role("link", name="Mock iPhone")).to_be_visible(timeout=10000)
    assert response.ok
    response_data = await response.json()
    assert response_data==mock_response
    assert not failed_requests
    logger.info("Test Ends")
 
async def handle_route(route):
    assert "/bycat" in route.request.url
    await route.fulfill(
            status=200,  # HTTP status code
            content_type="application/json",  # MIME type
            body=json.dumps(mock_response)  # Response body
        )
    

def handle_request_failed(request, failed_requests:list):
    failed_requests.append(request.url)