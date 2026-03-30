import requests
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from the .env file
load_dotenv()

# Get the API keys from the .env file
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

# Initialize the GenAI client
client = genai.Client(api_key=GEMINI_API_KEY)

# Function to search YouTube for workout or recipe videos
def search_youtube(query):
    youtube_url = "https://www.googleapis.com/youtube/v3/search"
    
    # Define the YouTube API parameters
    params = {
        "key": YOUTUBE_API_KEY,  # Using the YouTube API key from the .env file
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": 3  # Limiting to 3 results
    }

    try:
        response = requests.get(youtube_url, params=params)
        response.raise_for_status()  # Check for HTTP errors

        items = response.json().get("items", [])
        return [
            {
                "title": item["snippet"]["title"],
                "link": f"https://www.youtube.com/watch?v={item['id']['videoId']}",
                "description": item["snippet"]["description"]
            }
            for item in items
        ]
    except Exception as e:
        print(f"[ERROR] YouTube search failed: {e}")
        return []

# Function to fetch general information from Gemini
def fetch_general_info(query):
    try:
        # Generate content from Gemini
        response = client.models.generate_content(
            model="gemini-2.5-flash",  # Use the correct Gemini model version
            contents=query
        )

        # Get the full generated text from Gemini response
        generated_text = response.text

        # Return the full response from Gemini without limiting it
        return generated_text

    except Exception as e:
        print(f"[ERROR] Gemini API call failed: {e}")
        return "I'm sorry, I couldn't fetch the information. Please try again."
