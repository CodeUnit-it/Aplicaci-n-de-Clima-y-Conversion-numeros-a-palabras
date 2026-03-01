## Funciones de la Aplicación

La aplicación cuenta con las siguientes funciones:

1. **Consulta del Clima**:
   - Permite a los usuarios ingresar el nombre de una ciudad.
   - Al enviar el formulario, la aplicación realiza una solicitud a la API de OpenWeatherMap para obtener datos del clima actual.
   - Muestra información relevante como:
     - Temperatura actual.
     - Presión atmosférica.
     - Porcentaje de humedad.
     - Velocidad del viento.
     - Descripción del clima (por ejemplo, "nublado", "soleado").

2. **Conversión de Números a Palabras**:
   - Permite a los usuarios ingresar un número.
   - Al enviar el formulario, la aplicación convierte el número a su representación en palabras utilizando un servicio web.
   - Muestra el resultado de la conversión en la interfaz.

3. **Interfaz de Usuario Amigable**:
   - La aplicación utiliza Bootstrap para proporcionar un diseño responsivo y atractivo.
   - Los usuarios pueden navegar fácilmente entre las funciones de consulta del clima y conversión de números a palabras.

4. **Manejo de Errores**:
   - La aplicación maneja entradas no válidas, mostrando mensajes de error claros si la ciudad no se encuentra o si el número ingresado no es válido.