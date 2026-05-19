import requests

def climate(city):

    try:

        url=f"https://wttr.in/{city}?format=j1"

        response=requests.get(url)

        response.raise_for_status()

        if response.status_code == 200:

            print("SUCCESS")


        data=response.json()

        temperature = data["current_condition"][0]["temp_C"]

        weather_desc = data["current_condition"][0]["weatherDesc"][0]["value"]

        humidity = data["current_condition"][0]["humidity"]

        print(f"Weather in {city}")

        print("*"*40)

        print('temperature : ',temperature,"C")

        print()

        print('weather : ',weather_desc)

        print()

        print('humdity : ',humidity,"%")

        print()

        print('*'*40)

    except requests.exceptions.HTTPError as e:

        print(e)

    except Exception as E:
        
        print(E)    




    


city_name=input('enter city name: ')
climate(city_name)    