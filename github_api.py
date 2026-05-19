import requests
def GET_user(username):
    BASE_URL = "https://api.github.com"
    url=f"{BASE_URL}/users/{username}"
    try:
        response=requests.get(url)
        response.raise_for_status()
        print(response.status_code)
        data=response.json()
        print("GitHub user information")
        print("-"*40)
        print(f"usesrname:{data['login']}")
        print(f"name:{data['name']}")
        print(f"ID:{data['id']}")
        print(f"reposits:{data['public_repos']}")
        print("-"*40)
    except requests.response.HTTPError as ee:
        print(ee)
    except Exception as e:
        print(e)
user_name=input('enter username ')        
GET_user(user_name)        
    

