from utilities import assertions as a
from api.product_api import ProductAPI

async def test_product_listing(api_context):
    await items_details(api_context)

async def items_details(api_context):
    product_api= ProductAPI(api_context)
    
    response= await product_api.retrieve_all_products()

    response_data=await response.json()

    await a.assert_status_code(response,200)
    items=response_data["Items"]
    await a.assert_is_list(response_data,"Items")
    assert all("title" in item for item in items), "One item is missing 'title'"

    invalid_product=[item for item in items if not item["title"].strip()]
    assert not invalid_product, f"Products with empty 'title' are {[item['id'] for item in invalid_product]}"
