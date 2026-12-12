import pytest_asyncio
from playwright.async_api import async_playwright
from api.auth_api import AuthAPI
from api.cart_api import CartAPI

@pytest_asyncio.fixture(scope="session")
async def api_context():
    '''Fixture to create setup for API test'''
    async with async_playwright() as p:
        request_context=await p.request.new_context()
        try:
            yield request_context
        finally:
            await request_context.dispose()

@pytest_asyncio.fixture(scope="session")
async def auth_token(api_context):
    '''Fixture to fetch authentication token during login for API test'''
    auth_api=AuthAPI(api_context)
    token= await auth_api.login()
    return token

@pytest_asyncio.fixture(scope="function")
async def add_item_to_cart(api_context, auth_token):
    '''FIxture clear the cart, if its not empty, add item in cart and delete added item in teardown
      for API and Hybrid tests'''
    cart_api=CartAPI(api_context)
    # Start with an empty cart
    is_cart_empty = await cart_api.clear_cart(auth_token)
    assert is_cart_empty, "Cart was not empty before test"
    payload= await cart_api.add_product_to_cart(4,auth_token)
    try:
        yield payload
    finally:
         # Final cleanup
        is_cart_empty = await cart_api.clear_cart(auth_token)
        assert is_cart_empty, "Cart cleanup failed after test"

####################################################################
import pytest
import os

headless=os.getenv("CI", "False").lower()=="true"

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)
    
@pytest_asyncio.fixture(scope="session")
async def browser():
    ''' Fixture to initialise browser for UI test'''
    browser=None
    async with async_playwright() as p:
        browser=await p.firefox.launch(headless=headless)
        try:
            yield browser
        finally:
            if browser != None:
                await browser.close()

@pytest_asyncio.fixture(scope="function")
async def context(browser):
    ''' Fixture to initialise context for UI test'''
    context=None
    context=await browser.new_context()
    try:
        yield context
    finally:
        if context!=None:
            await context.close()

@pytest_asyncio.fixture(scope="function")
async def page(context, request):
    ''' Fixture to initialise page for UI test'''
    
    page=None
    if context is not  None:
        page=await context.new_page()
    try:
        yield page
        if request.node.rep_call.failed:
           test_name = request.node.name
           screenshot_path = f"reports/screenshots/{test_name}.png"
           await page.screenshot(path=screenshot_path)
    finally:
        if page is not None:
            await page.close()
        

