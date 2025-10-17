#get country code of India Australia Nepal or else return Not Found
country_code = {
    'India': '0091',
    'Australia': '0025',
    'Nepal': '00977'
}


print("Country code for India -")
print(country_code.get('India', 'Not Found'))

print("Country code for Japan -")
print(country_code.get('Japan', 'Not Found'))

print("Country code for Australia -")
print(country_code.get('Australia', 'Not Found'))

print("Country code for Nepal -")
print(country_code.get('Nepal', 'Not Found'))