import json
import requests

def StandardTrack(info):
    try:
        print("Country: " + info['country_name'])
        print("Continent: " + info['continent_name'])
        print("Cords: " + str(info['latitude']) + "," + str(info['longitude']))
        print("Organisation: " + info['organisation'])
    except:
        print("Website is down")

def DetailedTack(info):
    try:
        print("Country: " + info['country_name'])
        print("Continent: " + info['continent_name'])
        print("Cords: " + str(info['latitude']) + "," + str(info['longitude']))
        print("Organisation: " + info['organisation'])
        print("Currency name: " + info['currency']['name'])
        print("Time zone name: " + info['time_zone']['name'])
        print("Time zone offset: " + info['time_zone']['offset'])
        print("Time zone current: time: " + info['time_zone']['current_time'])
        print("Hidden by tor: " + str(info['threat']['is_tor']))
        print("Hidden by proxy: " + str(info['threat']['is_proxy']))
    except:
        print("Website is down")

def TrackFound():
    try:
        ip = input("ip: ")
        res = requests.get("https://api.ipdata.co/" + ip)
        info = json.loads(res.text)
    except:
        print("Wrong ip")
        exit(0)
    extract = input("Standard/1 or Detailed/2: ")
    if extract == "Standard" or extract == "1":
        StandardTrack(info)
    elif extract == "Detailed" or extract == "2":
        DetailedTack(info)
    else:
        print("Try again")

if __name__ == '__main__':
    TrackFound()
