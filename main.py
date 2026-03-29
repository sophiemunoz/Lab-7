import requests
import json
from datetime import datetime


def get_rickandmorty_character(character_id=1):
    """
    Fetch and display character information from Rick and Morty API
    API endpoint: https://rickandmortyapi.com/api/character/{id}
    No authentication required [citation:3]
    """

    # Base URL for Rick and Morty API
    base_url = "https://rickandmortyapi.com/api/character/"

    try:
        # Make API request
        complete_url = base_url + str(character_id)
        response = requests.get(complete_url)

        # Check if request was successful
        if response.status_code == 200:
            # Parse JSON response
            character_data = response.json()

            # Display structured information
            print("\n" + "="*50)
            print(f"🎭 RICK AND MORTY CHARACTER INFORMATION")
            print("="*50)
            print(f"📛 Name:        {character_data.get('name', 'N/A')}")
            print(f"🌟 Status:      {character_data.get('status', 'N/A')}")
            print(f"🧬 Species:     {character_data.get('species', 'N/A')}")
            print(f"🎭 Type:        {character_data.get('type', 'No type')}")
            print(f"♂️ Gender:      {character_data.get('gender', 'N/A')}")
            print(
                f"📍 Origin:      {character_data.get('origin', {}).get('name', 'N/A')}")
            print(
                f"🏠 Location:    {character_data.get('location', {}).get('name', 'N/A')}")
            print(f"🖼️  Image:       {character_data.get('image', 'N/A')}")
            print(
                f"📺 Episodes:    {len(character_data.get('episode', []))} episodes")
            print("="*50)

        else:
            print(
                f"❌ Error: Unable to fetch character data. Status code: {response.status_code}")
            print("   Try a different character ID (1-826)")

    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
    except json.JSONDecodeError as e:
        print(f"❌ JSON parsing error: {e}")


def get_multiple_characters():
    """
    Bonus: Fetch and display multiple characters with pagination
    """
    print("\n📋 FETCHING CHARACTER LIST (First Page)")
    print("-" * 50)

    try:
        response = requests.get("https://rickandmortyapi.com/api/character")
        if response.status_code == 200:
            data = response.json()
            results = data.get('results', [])

            print(f"\n{'ID':<5} {'Name':<25} {'Status':<12} {'Species':<15}")
            print("-" * 60)

            for character in results[:10]:  # Show first 10 characters
                print(f"{character['id']:<5} {character['name']:<25} "
                      f"{character['status']:<12} {character['species']:<15}")

            print(
                f"\n📊 Total characters available: {data.get('info', {}).get('count', 'N/A')}")
            print(f"📄 Total pages: {data.get('info', {}).get('pages', 'N/A')}")

    except Exception as e:
        print(f"❌ Error fetching character list: {e}")


# Main execution
if __name__ == "__main__":
    print("🎬 RICK AND MORTY API EXPLORER")
    print("API Documentation: https://rickandmortyapi.com/documentation")

    # Fetch a specific character (Rick Sanchez is ID 1)
    get_rickandmorty_character(15)

    # Optional: Show multiple characters
    get_multiple_characters()


def get_weather_data(city_name, api_key):
    """
    Fetch and display weather data from OpenWeatherMap API
    API endpoint: api.openweathermap.org/data/2.5/weather
    Requires free API key from openweathermap.org [citation:1][citation:7]
    """

    # Base URL for OpenWeatherMap API
    base_url = "http://api.openweathermap.org/data/2.5/weather"

    try:
        # Build complete URL with parameters
        complete_url = f"{base_url}?q={city_name}&appid={api_key}&units=metric"

        # Make API request
        response = requests.get(complete_url)
        data = response.json()

        # Check if city was found (cod 200 means success)
        if data.get("cod") != "404":

            # Extract main weather data
            main_data = data.get("main", {})
            weather_data = data.get("weather", [{}])[0]
            wind_data = data.get("wind", {})
            sys_data = data.get("sys", {})

            # Format and display information
            print("\n" + "="*55)
            print(f"🌍 WEATHER INFORMATION FOR {city_name.upper()}")
            print("="*55)
            print(
                f"📍 Location:     {city_name}, {sys_data.get('country', 'N/A')}")
            print(
                f"🕐 Time:         {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("-" * 55)
            print(f"🌡️ Temperature:   {main_data.get('temp', 'N/A')}°C")
            print(f"🌡️ Feels Like:    {main_data.get('feels_like', 'N/A')}°C")
            print(f"📊 Humidity:      {main_data.get('humidity', 'N/A')}%")
            print(f"💨 Pressure:      {main_data.get('pressure', 'N/A')} hPa")
            print("="*55)

        else:
            print(f"❌ Error: City '{city_name}' not found!")
            print("   Please check the city name and try again.")

    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
    except json.JSONDecodeError as e:
        print(f"❌ JSON parsing error: {e}")


# Main execution for OpenWeatherMap
if __name__ == "__main__":
    print("🌤️ OPENWEATHERMAP WEATHER FORECAST")
    print("=" * 40)

    # Get API key from user or environment variable
    # Sign up at: https://home.openweathermap.org/users/sign_up [citation:1][citation:7]
    API_KEY = "6cd049ff47bb657215f23fbbd18ced20"

    if API_KEY:
        city = input("Enter city name (e.g., London, Tokyo, Moscow): ").strip()
        if city:
            get_weather_data(city, API_KEY)
        else:
            print("❌ City name cannot be empty!")
    else:
        print("❌ API key is required!")
        print("Get your free API key at: https://home.openweathermap.org/users/sign_up")
