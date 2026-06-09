import json
import requests

print("🔄 Fetching live trend data from API...")

# URL for top trending anime
url = "https://api.jikan.moe/v4/top/anime"

try:
    # Send a request to the website API
    response = requests.get(url)
    response.raise_for_status()  # Check for errors
    raw_data = response.json()

    cleaned_profiles = []

    # Loop through the top 5 trending items to pull out the clean data we want
    for anime in raw_data["data"][:5]:
        profile = {
            "title": anime["title"],
            "rank": anime["rank"],
            "score": anime["score"],
            "image": anime["images"]["jpg"]["large_image_url"],
            "synopsis": anime["synopsis"][:150] + "..." if anime["synopsis"] else "No description available."
        }
        cleaned_profiles.append(profile)

    # Save this clean data as a tiny file for our webpage to use
    with open("trends.json", "w") as f:
        json.dump(cleaned_profiles, f, indent=4)

    print("✅ Success! Clean data saved to 'trends.json'. ready for the webpage!")

except Exception as e:
    print(f"❌ Error fetching data: {e}")