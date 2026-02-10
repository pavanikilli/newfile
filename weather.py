import requests
APIKEY="6b08537a7f7696df75b66686711cb1e5"
City=input("Enter a city to get its weather report..")
#City="mumbai"
data=requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={City}&appid={APIKEY}")
responseData=data.json()
print(responseData)
print()
print(f"{City} has temperature of=>",responseData["main"]["temp"],"k")
print(f"{City} has Humidity of=>",responseData["main"]["humidity"],"%")
