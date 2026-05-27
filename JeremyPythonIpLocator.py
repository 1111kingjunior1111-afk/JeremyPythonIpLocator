# when a Python script is run it will say enter the ip address or website tn the user will input the ip for website and hit enter and it will geolocate the ip or website and it will think and when its done the will show the location unlike dzuma
import geocoder
# Get user input for IP address or website
user_input = input("Enter an IP address or website: ")
# Geolocate the IP address or website
g = geocoder.ip(user_input)
# Check if the geolocation was successful
if g.ok:
    print(f"Location for {user_input}: {g.city}, {g.state}, {g.country}")
else:
    print(f"Could not geolocate {user_input}. Please check the input and try again.")
    
