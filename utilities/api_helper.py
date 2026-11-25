from utilities import assertions as a

async def get_validated_items(response):
    await a.assert_status_code(response,200)
    response_data=await response.json()
    assert response_data["Items"]
    await a.assert_is_list(response_data,"Items")
    items_list=response_data["Items"]
    return items_list