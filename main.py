import numpy as np
from scipy.constants import convert_temperature
celsius_temp = 25.0
fahrenheit_temp = convert_temperature(celsius_temp, 'celsius', 'fahrenheit')
print(f"{celsius_temp}°C é igual a {fahrenheit_temp}°F")