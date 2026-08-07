import requests

def fectch_random_user_freeapi():#name given that we are fetching a user from api
    url="https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response=requests.get(url) #it request the website to get the data from it
    data=response.json() #python cannot directly work with json string hence convert json to python dict

    if data["success"] and "data" in data:
        user_data=data["data"]
        username=user_data["login"]["username"]
        country=user_data["location"]["country"]
        return username, country
    else:
        raise Exception("failed to fetch the user data")

def main():
    try:
        username, country=fectch_random_user_freeapi()
        print(f"username: {username} \nCountry:{country}")
    except Exception as e:
        print(str(e))
if __name__ == "__main__":
    main()