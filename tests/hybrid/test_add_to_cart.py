from playwright.async_api import Page,expect
from utilities import api_helper 
from utilities import assertions as a
import pytest
from utilities.auth_helpers import goto_url, login, logout
from pages.cart_page import CartPage
from pages.product_page import ProductPage
from api.cart_api import CartAPI

@pytest.mark.parametrize("category",('Phones','Laptops','Monitors'))
async def test_ui_add_to_cart_api_verification(page:Page,api_context, auth_token, category):
    #load homepage
    homepage=await goto_url(page)
    #login
    await login(page,homepage,"reetikas", "admin")
    productpage=ProductPage(page)
    cart_opened = False
    try:
        
        #select category
        async with page.expect_response("**/bycat", timeout=60000) as response:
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
        cart_opened = True
        await expect(homepage.cart_placeorder_locator).to_be_visible(timeout=50000)
        await api_verification(page,api_context,auth_token)
    finally:
        if cart_opened:
            cartpage = CartPage(page)
            await cartpage.delete_single_item()

    await logout(homepage)

async def api_verification(page, api_context, auth_token):
    cartpage=CartPage(page)
    api_items = await cart_items_details(api_context, auth_token)
    await expect(cartpage.row_locator.first).to_be_visible(timeout=60000)
    ui_items=await cartpage.read_rows()
    print("ui_items", ui_items)
    assert len(ui_items) == 1
    assert len(api_items) == 1
    assert ui_items[0][1] == api_items[0]

async def cart_items_details(api_context, auth_token):
    cartapi=CartAPI(api_context)
    cart_response=await cartapi.retrieve_cart_prodid(auth_token)
    api_items = await api_helper.get_validated_items(cart_response,allow_empty=False)
    product_details=[]
    for item in api_items:
        cart_prod_response=await cartapi.retrieve_cart_prod_details(item["prod_id"])
        response_data=await cart_prod_response.json()
        product_details.append(response_data["title"])
    return product_details


async def test_api_add_to_cart_ui_verification(api_context,page, add_item_to_cart):
    cartapi=CartAPI(api_context)
    cart_response=await cartapi.retrieve_cart_prod_details(add_item_to_cart["prod_id"])
    assert cart_response.status==200
    cart_data=await cart_response.json()
    assert cart_data["title"] 
    #verify cart details from UI
    await ui_verification(page, cart_data["title"])

async def ui_verification(page, products_title):
    #load homepage
    homepage=await goto_url(page)
    cartpage=CartPage(page)
    #login
    await login(page,homepage,"reetikas", "admin")
    try:
        await homepage.navigate_to_cart()
        await expect(cartpage.row_locator.first).to_be_visible(timeout=60000)
        ui_list=await cartpage.read_rows()
        assert len(ui_list)==1
        assert ui_list[0][1]==products_title

    finally:
        # await cartpage.clear_cart()
        await logout(homepage)
