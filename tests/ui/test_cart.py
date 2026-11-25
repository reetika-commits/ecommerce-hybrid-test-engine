from playwright.async_api import Page, expect
from utilities.auth_helpers import goto_url, login, logout
from pages.cart_page import CartPage

async def test_cart_is_populated(page:Page):
    #go to url
    homepage=await goto_url(page)
    # login
    await login(page,homepage,"reetikas", "admin")
    cartpage=CartPage(page)
    try:
        # navigate to cart
        await homepage.navigate_to_cart()
        await expect(page).to_have_url("https://www.demoblaze.com/cart.html")
        # await expect(cartpage.item_table_locator).to_be_visible(),"The cart is empty"
        # await expect(cartpage.row_locator.first).to_be_visible(timeout=70000),"The cart is empty"
        row_count=await cartpage.row_locator.count()
        assert row_count  >0,"The cart is empty"
        row_data=await cartpage.read_rows()

        assert len(row_data)==row_count
        
        assert all(title[1] for title in row_data)
    finally:
        await cartpage.delete_all_items()
        await logout(homepage)