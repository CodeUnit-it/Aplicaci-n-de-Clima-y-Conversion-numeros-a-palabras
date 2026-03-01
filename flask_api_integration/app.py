from flask import Flask, render_template, request
from clima import get_wheater  
from zeep import Client

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/clima', methods=['GET', 'POST'])
def clima():
    weather_data = None
    error = None
    if request.method == 'POST':
        city = request.form['city']
        weather_data = get_wheater(city)
        if not weather_data:
            error = "Ciudad no encontrada/inexistente"
        else: 
            weather_data['city'] = city
    return render_template('clima.html', weather=weather_data, error=error)

@app.route('/conversion', methods=['GET', 'POST'])
def conversion():
    result = None
    error = None
    if request.method == 'POST':
        try:
            number = int(request.form['number'])
            if number < 0:
                raise ValueError("El número debe ser positivo.")
            result = convert_number_to_words(number)
        except ValueError as e:
            error = str(e)
    return render_template('conversion.html', result=result, error=error)

def convert_number_to_words(number):
    wsdl = 'http://www.dataaccess.com/webservicesserver/NumberConversion.wso?WSDL'
    client = Client(wsdl)
    response = client.service.NumberToWords(number)
    return response

if __name__ == '__main__':
    app.run(debug=True)