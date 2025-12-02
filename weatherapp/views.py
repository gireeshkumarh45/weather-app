from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

def home(request):
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'indore'

    # OpenWeather API
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=7084b9e9fed1a28396fa359e827cdc60'
    PARAMS = {'units': 'metric'}

    # Google Custom Search API (for city image)
    API_KEY = 'AIzaSyD-gWzBUFIOCXV5Sv8sCScESDN5wqE1apk'
    SEARCH_ENGINE_ID = '44e77590303004949'
    query = city + " city 1920x1080"
    searchType = 'image'

    city_url = (
        f"https://www.googleapis.com/customsearch/v1?"
        f"key={API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}&searchType={searchType}&imgSize=large"
    )

    try:
        # Get city image
        img_data = requests.get(city_url).json()
        search_items = img_data.get("items")
        if search_items:
            image_url = search_items[0]['link']
        else:
            image_url = "https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600"
    except:
        image_url = "https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600"

    try:
        # Get weather data
        data = requests.get(url, params=PARAMS).json()
        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occurred': False,
            'image_url': image_url
        })

    except Exception as e:
        print("❌ Error fetching weather data:", e)
        messages.error(request, 'City data not available.')
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': day,
            'city': city,
            'exception_occurred': True,
            'image_url': "https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600"
        })
