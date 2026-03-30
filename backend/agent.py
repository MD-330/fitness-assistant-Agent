# agent.py

from tools import search_youtube, fetch_general_info

# Function to process user input and decide where to route the query
def process_request(user_input):
    # Convert input to lowercase for easier processing
    user_input_lower = user_input.lower()

    # Debugging log to see the user input and its status
    print(f"User input: {user_input}")

    # If the query is related to video (workouts or recipes), search YouTube
    if "workout" in user_input_lower or "exercise" in user_input_lower or "video" in user_input_lower or "recipe" in user_input_lower:
        print("Detected query related to workout or recipe. Searching YouTube...")
        return search_youtube(user_input)
    
    # If the query is related to general health/training (e.g., "How many times should I train per week?")
    elif "how many times" in user_input_lower or "train" in user_input_lower or "calories" in user_input_lower or "workout" in user_input_lower:
        print("Detected query related to health or training. Fetching from Gemini...")
        return fetch_general_info(user_input)  # Get dynamic response from Gemini
    
    # Default case if no clear intent is detected
    else:
        print("No matching intent found. Returning default message.")
        return "Sorry, I couldn't understand your query. Please try rephrasing."

