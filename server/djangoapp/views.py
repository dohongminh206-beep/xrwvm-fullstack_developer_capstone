# Uncomment the required imports before adding the code

# from django.shortcuts import render
# from django.http import HttpResponseRedirect, HttpResponse
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404, render, redirect
# from django.contrib.auth import logout
# from django.contrib import messages
# from datetime import datetime

from django.http import JsonResponse
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.db import IntegrityError
from .models import CarMake, CarModel
from . import restapis
import requests
import logging
import json
from django.views.decorators.csrf import csrf_exempt
# from .populate import initiate


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

def logout_request(request):
    username = request.user.username if request.user.is_authenticated else ''
    logout(request)
    return JsonResponse({'userName': username, 'status': 'Logged out'})

@csrf_exempt
def registration(request):
    if request.method != 'POST':
        return JsonResponse({'message': 'POST required'}, status=405)
    try:
        data = json.loads(request.body)
        username = data.get('userName', '').strip()
        password = data.get('password', '')
        if not username or not password:
            return JsonResponse({'message': 'Username and password are required'}, status=400)
        user = User.objects.create_user(username=username, password=password,
                                        first_name=data.get('firstName', ''),
                                        last_name=data.get('lastName', ''))
        login(request, user)
        return JsonResponse({'userName': user.username, 'status': 'Authenticated'})
    except (ValueError, TypeError):
        return JsonResponse({'message': 'Invalid JSON'}, status=400)
    except IntegrityError:
        return JsonResponse({'message': 'Username already exists'}, status=409)

def get_cars(request):
    records = [{'CarMake': model.car_make.name, 'CarModel': model.name, 'year': model.year}
               for model in CarModel.objects.select_related('car_make').all()]
    return JsonResponse({'CarModels': records})

def get_dealerships(request, state=None):
    try:
        suffix = '' if state in (None, 'All') else '/' + state
        return JsonResponse({'status': 200, 'dealers': restapis.get_request('fetchDealers' + suffix)})
    except requests.RequestException:
        return JsonResponse({'status': 503, 'message': 'Dealership service unavailable'}, status=503)

def get_dealer_details(request, dealer_id):
    try:
        return JsonResponse({'status': 200, 'dealer': restapis.get_request(f'fetchDealer/{dealer_id}')})
    except requests.RequestException:
        return JsonResponse({'status': 503, 'message': 'Dealership service unavailable'}, status=503)

def get_dealer_reviews(request, dealer_id):
    try:
        reviews = restapis.get_request(f'fetchReviews/dealer/{dealer_id}')
        for review in reviews:
            try:
                result = restapis.analyze_review_sentiments(review.get('review', ''))
                review['sentiment'] = result.get('sentiment', 'neutral')
            except requests.RequestException:
                review['sentiment'] = 'neutral'
        return JsonResponse({'status': 200, 'reviews': reviews})
    except requests.RequestException:
        return JsonResponse({'status': 503, 'message': 'Review service unavailable'}, status=503)

@csrf_exempt
def add_review(request):
    if not request.user.is_authenticated:
        return JsonResponse({'message': 'Login required'}, status=401)
    if request.method != 'POST':
        return JsonResponse({'message': 'POST required'}, status=405)
    try:
        result = restapis.post_review(json.loads(request.body))
        return JsonResponse({'status': 200, 'review': result})
    except (ValueError, TypeError):
        return JsonResponse({'message': 'Invalid JSON'}, status=400)
    except requests.RequestException:
        return JsonResponse({'message': 'Review service unavailable'}, status=503)

# Create a `logout_request` view to handle sign out request
# def logout_request(request):
# ...

# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration(request):
# ...

# # Update the `get_dealerships` view to render the index page with
# a list of dealerships
# def get_dealerships(request):
# ...

# Create a `get_dealer_reviews` view to render the reviews of a dealer
# def get_dealer_reviews(request,dealer_id):
# ...

# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
# def add_review(request):
# ...

