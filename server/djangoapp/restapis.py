# Uncomment the imports below before you add the function code
import requests
import os
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv(
    'backend_url', default="http://localhost:3030")
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/")

# def get_request(endpoint, **kwargs):
# Add code for get requests to back end

# def analyze_review_sentiments(text):
# request_url = sentiment_analyzer_url+"analyze/"+text
# Add code for retrieving sentiments

# def post_review(data_dict):
# Add code for posting review

def get_request(endpoint, **kwargs):
    response = requests.get(f"{backend_url.rstrip('/')}/{endpoint.lstrip('/')}", params=kwargs, timeout=10)
    response.raise_for_status()
    return response.json()

def analyze_review_sentiments(text):
    from urllib.parse import quote
    response = requests.get(f"{sentiment_analyzer_url.rstrip('/')}/analyze/{quote(text, safe='')}", timeout=10)
    response.raise_for_status()
    return response.json()

def post_review(data_dict):
    response = requests.post(f"{backend_url.rstrip('/')}/insert_review", json=data_dict, timeout=10)
    response.raise_for_status()
    return response.json()

