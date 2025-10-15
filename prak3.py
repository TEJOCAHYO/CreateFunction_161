#1
def konversi(value, suhu ):
    if suhu == 'C':
        return (value * 9/5) + 32
    elif suhu == 'F':
        return (value - 32) * 5/9
    else:
        raise ValueError ("Suhu tidak valid. Gunakan 'C' untuk Celsius atau 'F' untuk Fahrenheit.")
print(konversi(100, 'C'))  # Output: 212.0
print(konversi(32, 'F'))   # Output: 0.0  
