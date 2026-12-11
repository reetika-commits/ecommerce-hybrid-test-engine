from playwright.async_api import Page, expect

class CartPage:
    def __init__(self, page:Page):
        self.page=page
        self.item_table_locator=self.page.locator(
            "//table[@class='table table-bordered table-hover table-striped']/tbody")
        self.row_locator=self.item_table_locator.locator("tr")


    async def read_rows(self):
        data=[]
        row_count=await self.row_locator.count()
        print(row_count)
        for index in range(row_count):
            data.append(await self.row_locator.nth(index).locator("td").all_inner_texts())
        return data

    async def delete_all_items(self):
        row_count=await self.row_locator.count()

        while row_count>0:
            await self.row_locator.first.locator("td").get_by_role("link", name="Delete").click()
            await expect(self.row_locator).to_have_count(row_count - 1)
            row_count=await self.row_locator.count()

    async def clear_cart(self):
        await expect(self.page).to_have_url("https://www.demoblaze.com/cart.html")
        await expect(self.item_table_locator).to_be_visible(timeout=60000)
        row_count=await self.row_locator.count()
        await self.delete_all_items()

    async def delete_single_item(self):
        await expect(self.page).to_have_url("https://www.demoblaze.com/cart.html")
        await expect(self.item_table_locator).to_be_visible(timeout=60000)
        row_count=await self.row_locator.count()
        if row_count ==1:
            await self.row_locator.first.locator("td").get_by_role("link", name="Delete").click()
            await expect(self.row_locator).to_have_count(0)

