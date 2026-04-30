# Import necessary libraries
from dotenv import load_dotenv
import requests
import os
import json

# Load environment variables from .env file
load_dotenv()

# Define the API endpoint and parameters for the request
url = "https://zillow.realtyapi.io/search/bymapbounds"

# Define the parameters for the API request
params = {
    "eastLongitude": "-71.50",
    "northLatitude": "45.02",
    "southLatitude": "42.75",
    "westLongitude": "-73.44",
    "page": "1",
    "sortOrder": "Homes_for_you",
    "listingStatus": "For_Sale",
    "bed_min": "No_Min",
    "bed_max": "No_Max",
    "bathrooms": "Any",
    "homeType": "Houses, Townhomes, Multi-family, Condos/Co-ops, Lots-Land, Apartments, Manufactured",
    "maxHOA": "Any",
    "listingTypeOptions": "Agent listed,New Construction,Fore-closures,Auctions",
    "parkingSpots": "Any",
    "mustHaveBasement": "No",
    "daysOnZillow": "Any",
    "soldInLast": "Any"
}

# Set up the headers with the API key from environment variables
headers = {
    "x-realtyapi-key": os.getenv("REALTY_API_KEY")
}

# Make the GET request to the API
response = requests.get(url, headers=headers, params=params)

# Dump the response to a JSON file for further analysis
with open("response.json", "w") as f:
	json.dump(response.json(), f, indent=4)
