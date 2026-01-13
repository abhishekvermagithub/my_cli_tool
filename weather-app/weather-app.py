print('*** Welcome to Our Weather App ***\n')             #Project title

import requests
import os
api_key = os.getenv('my_api_key')                         #my api key from OpenWeather

if not api_key:
    print("API key not found!")
    exit()

while True:
    city = input('Enter City (or q/Q for Exit): ')        #User input
    if city.lower() == 'q':      
        print('Thank you, See you again!')
        break

    response = requests.get(                        #Receiving data from OpenWeather server
        f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric')

    data = response.json()                          #Received data convert to json

    if data.get('cod') == '404':                    #Error for wrong input
        print('City not found! Please enter a valid city name.')
        continue
    else:
        temp = round(data['main']['temp'])          #Data formating
        humidity = data['main']['humidity']
        wind = round(data['wind']['speed']*3.6)
        weather = data['weather'][0]['main']

        print(f'The Weather is: {weather}')         #Print data values
        print(f'Temperature: {temp}°C')
        print(f'Humidity: {humidity}%')
        print(f'Wind Speed: {wind} km/h')