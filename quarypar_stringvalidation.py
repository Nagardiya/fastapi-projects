#Query parameter string validation ka matlab sirf condition lagana nahi hai Ye hota hai:
#type check
#required/optional
#length limit
#pattern check
# #allowed values




#from fastapi import FastAPI

#app = FastAPI()


#@app.get("/items/")
#async def read_items(q: str | None = None):
 #  results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
  #  if q:
   #     results.update({"q": q})
   # return results


from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI()


@app.get("/items/")
async def read_items(q: Annotated[str | None, Query(max_length=50)] = None):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results

