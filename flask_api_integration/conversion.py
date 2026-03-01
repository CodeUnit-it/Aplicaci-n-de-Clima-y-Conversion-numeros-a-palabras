from flask import Flask, render_template, request
from zeep import Client

app = Flask(__name__)

def convert_number_to_words(number):
    wsdl = 'http://www.dataaccess.com/webservicesserver/NumberConversion.wso?WSDL'
    client = Client(wsdl)
    response = client.service.NumberToWords(number)
    return response

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    if request.method == 'POST':
        try:
            number = int(request.form['number'])
            if number < 0:
                raise ValueError("El numero debe ser positivo.")
            result = convert_number_to_words(number)
        except ValueError as e:
            error = str(e)
    return render_template('numero.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)