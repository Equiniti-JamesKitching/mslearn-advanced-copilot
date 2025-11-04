import json
from os.path import dirname, abspath, join
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles


current_dir = dirname(abspath(__file__))
wellknown_path = join(current_dir, ".well-known")
historical_data = join(current_dir, "weather.json")

app = FastAPI()
app.mount("/.well-known", StaticFiles(directory=wellknown_path), name="static")


# load historical json data and serialize it:
with open(historical_data, "r") as f:
    data = json.load(f)

@app.get('/')
def root():
    """
    Allows to open the API documentation in the browser directly instead of
    requiring to open the /docs path.
    """
    return RedirectResponse(url='/docs', status_code=301)


@app.get('/countries')
def countries():
    """
    Get all available countries/regions.
    
    Returns:
        list: A list of all available countries/regions.
    """
    return list(data.keys())


@app.get('/countries/{country}/cities')
def get_cities(country: str):
    """
    Get all cities for a specific country/region.
    
    Parameters:
        country (str): The name of the country/region.
    
    Returns:
        list: A list of cities available for the specified country/region.
    
    Raises:
        HTTPException: If the country is not found in the data.
    """
    if country not in data:
        raise HTTPException(status_code=404, detail=f"Country '{country}' not found")
    
    return list(data[country].keys())


@app.get('/countries/{country}/{city}/{month}')
def monthly_average(country: str, city: str, month: str):
    """
    Get monthly weather averages for a specific city.
    
    Parameters:
        country (str): The name of the country/region.
        city (str): The name of the city.
        month (str): The name of the month.
    
    Returns:
        dict: Weather data containing high and low temperatures.
    """
    return data[country][city][month]

# Generate the OpenAPI schema:
openapi_schema = app.openapi()
with open(join(wellknown_path, "openapi.json"), "w") as f:
    json.dump(openapi_schema, f)