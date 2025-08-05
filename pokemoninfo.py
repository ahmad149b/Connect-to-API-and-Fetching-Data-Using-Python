import requests

base_url = 'https://pokeapi.co/api/v2/'

def get_pokemon_info(name):

    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    
    if response.status_code == 200:
        pokemon_data = response.json()
        return pokemon_data
    else:
        print("Data did not retrieved or Incorrect Pokemon name")

name = input("Enter a  Pokemon name : ").lower()
pokemon_info = get_pokemon_info(name)

print(f"Name : {pokemon_info["name"]}")
print(f"Id : {pokemon_info["id"]}")
print(f"Weight : {pokemon_info["weight"]}")
print(f"Height : {pokemon_info["height"]}")
