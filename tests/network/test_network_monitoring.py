from playwright.async_api import Page
from pages.product_page import ProductPage
from utilities.logger import get_logger

logger=get_logger(__name__)
async def test_homepage(page:Page):
    logger.info("Test Starting")
    page.on("request", handle_request)
    page.on("response", handle_response)
    page.on("requestfailed", handle_request_failed)
    await page.goto("https://www.demoblaze.com/", timeout=60000)
    productpage = ProductPage(page)
    async with page.expect_response("**/bycat", timeout=60000) as response_info:
        await productpage.select_product_category("Phones")
        
    response = await response_info.value
    request=response.request
    assert request.method=="POST"
    assert request.post_data_json == {"cat": "phone"}

    response_data=await response.json()
    assert response.ok
    assert response.url.endswith("/bycat")
    assert response_data
    assert isinstance(response_data["Items"],list)
    assert len(response_data["Items"])>0

def handle_request(request):
    logger.debug(
    "Method: %s | Resource: %s | URL: %s",
    request.method,
    request.resource_type,
    request.url
    )
    
    if request.resource_type in ("xhr","fetch") and request.method=="POST":
        logger.debug(request.resource_type)
        logger.debug(request.post_data)



def handle_response(response):
    logger.debug(response.status_text)

def handle_request_failed(request):
    logger.debug(request.url)
    logger.debug(request.failure)