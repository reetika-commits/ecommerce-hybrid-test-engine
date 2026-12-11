import pytest
from pages.cart_page import CartPage
from pages.product_page import ProductPage
from playwright.async_api import Page, expect
from utilities.auth_helpers import goto_url,login,logout

@pytest.mark.parametrize(
    "ui_category, api_category",
    [
        ("Phones", "phone"),
        ("Laptops", "notebook"),
        ("Monitors", "monitor")
    ]
)
async def test_category(page:Page,ui_category,api_category ):
    homepage=await goto_url(page)
    await login(page,homepage,"reetikas", "admin")
    product_list = await get_product_list(page, ui_category)
    try:
        assert product_list, "No products returned"
        assert all(item["cat"] == api_category for item in product_list)
    finally:
        await logout(homepage)

@pytest.mark.parametrize("category",('Laptops','Monitors','Phones'))
async def test_all_product_titles(page,category):
    homepage=await goto_url(page)
    await login(page,homepage,"reetikas", "admin")
    response_product_list=await get_product_list(page,category)
    try:
        productpage=ProductPage(page)
        ui_product_list=await productpage.get_all_products()
        title_list=[item["title"] for item in response_product_list]
        assert ui_product_list ==title_list
    finally:
        await logout(homepage)

@pytest.mark.parametrize("category",('Laptops','Monitors','Phones'))
async def test_add_product_to_cart(page:Page, category):
    #load homepage
    homepage=await goto_url(page)
    # login
    await login(page,homepage,"reetikas", "admin")
    productpage=ProductPage(page)
    cart_opened = False
    try:
        #select category
        async with page.expect_response("**/bycat", timeout=60000):
            await productpage.select_product_category(category)
        
        # get product list
        ui_product_list=await productpage.get_all_products()
        #click on first product
        assert ui_product_list
        await productpage.click_product(ui_product_list[0])
        
        ### handle alert
        async with page.expect_event('dialog', timeout=60000) as alert_info:
            # add product to cart
            await productpage.add_to_cart()

            dialog=await alert_info.value
            assert dialog.type=='alert'
            assert dialog.message=="Product added."
            await dialog.accept()

        #click cart on homepage
        await homepage.navigate_to_cart()
        await expect(homepage.cart_placeorder_locator).to_be_visible(timeout=50000)
        cart_opened = True
    finally:
        if cart_opened:
            cartpage=CartPage(page)
            await cartpage.clear_cart()
        await logout(homepage)


async def get_product_list(page,category):
    productpage=ProductPage(page)
    async with page.expect_response("**/bycat") as response:
        await productpage.select_product_category(category)
        
    response_data=await response.value
    product_list=await response_data.json()
    return product_list["Items"]


