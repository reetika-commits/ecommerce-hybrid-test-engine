from utilities import assertions as a

async def get_validated_items(response,allow_empty=False):
    items_list=[]
    await a.assert_status_code(response,200)
    response_data=await response.json()
    await a.assert_is_list(response_data,"Items")
    items_list=response_data["Items"]
    if not allow_empty:
        assert items_list
    return items_list