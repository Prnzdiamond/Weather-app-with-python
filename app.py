from flask import Flask, render_template, request
import os
import requests
from dotenv import load_dotenv

load_dotenv()

controll = Flask(__name__)


@controll.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')
    else:

        city = request.form.get('city')
        apikey = os.getenv('OPENWEATHER_API_KEY')
        # print(apikey)
        weather = None
        error = None
        data = requests.get(
            f"https://api.weatherapi.com/v1/current.json?key={apikey}&q={city}&aqi=no")
        if city:
            response = requests.get(
                f"https://api.weatherapi.com/v1/current.json?key={apikey}&q={city}&aqi=no"
            )
            data = response.json()

            if 'location' in data:
                weather = {
                    'city': data['location']['name'],
                    'region': data['location']['region'],
                    'country': data['location']['country'],
                    'temperature': data['current']['temp_c'],
                    'feels_like': data['current']['feelslike_c'],
                    'humidity': data['current']['humidity'],
                    'wind_speed': data['current']['wind_kph'],
                    'pressure': data['current']['pressure_mb'],
                    'visibility': data['current']['vis_km'],
                    'condition': data['current']['condition']['text'],
                    'icon': data['current']['condition']['icon'],
                    'localtime': data['location']['localtime']
                }
            else:
                error = data.get('error', {}).get(
                    'message', 'Invalid city name. Please try again.')
        return render_template('index.html', weather=weather, error=error)


@controll.route('/about')
def about():
    return render_template('about.html')


controll.run(debug=True)
