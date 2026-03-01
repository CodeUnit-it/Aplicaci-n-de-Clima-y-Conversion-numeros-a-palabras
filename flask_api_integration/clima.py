import requests

def get_wheater(city):
    api_key = "136de7917e648603d6451519bef90d59"
    base_url="http://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}q={city}&lang=es&appid={api_key}&units=metric"
    response= requests.get(complete_url)
    
    if response.status_code == 200:
        data = response.json()
        main = data['main']
        wind = data['wind']
        weather_description = data['weather'][0]['description']
        
        return{'temperature': main['temp'],
               'pressure': main['pressure'],
               'humidity': main['humidity'],
               'wind_speed': wind['speed'],
               'description': weather_description}
        
            



#print(get_wheater("Buenos Aires"))