from flask import Flask, request, jsonify
from flask_cors import CORS  # Import CORS to handle cross-origin requests
from transformers import pipeline
from tools import search_youtube, fetch_general_info  # Import functions from tools.py
from waitress import serve  # Import Waitress to serve the app

import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for all domains (you can restrict it to specific domains if needed)
CORS(app)

# Load the pre-trained transformer model for zero-shot classification
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()  # Get the JSON data sent from frontend
    query = data.get('query')  # Extract the query text
    print(f"Received query: {query}")  # Log the query for debugging

    # Step 1: Identify the intent based on the query (using Hugging Face transformer model)
    intent = classify_query(query)
    print(f"Detected intent: {intent}")

    # Based on intent, choose the right action
    if intent == "video":
        youtube_results = search_youtube(query)  # Search for videos
        return jsonify({"results": youtube_results})
    
    elif intent == "recipe":
        # You can implement recipe search functionality here if needed
        recipe_results = search_youtube(query)  # For simplicity, using YouTube search for now
        return jsonify({"results": recipe_results})
    
    elif intent == "fitness":
        gemini_result = fetch_general_info(query)  # Get fitness info from Gemini
        formatted_result = format_gemini_response(gemini_result)
        return jsonify({"results": [{"title": "Gemini Response", "link": "#", "snippet": formatted_result}]})
    
    else:
        return jsonify({"results": [{"title": "Sorry", "link": "#", "snippet": "Sorry, I couldn't understand your request."}]})

# Classify the query dynamically using Hugging Face transformer model (zero-shot classification)
def classify_query(query):
    # Define candidate labels for classification
    candidate_labels = ["video", "recipe", "fitness", "unknown"]

    # Use the transformer model for zero-shot classification
    result = classifier(query, candidate_labels)
    
    # Get the label with the highest score
    intent = result['labels'][0]
    return intent

# Format the Gemini response (improves readability)
def format_gemini_response(response):
    # Ensure that the response is formatted properly with paragraphs, bullet points, etc.
    formatted = response.replace("\n", "<br>")  # Convert newlines to HTML breaks for better formatting
    formatted = f"<p>{formatted}</p>"
    return formatted

# Use Waitress to serve the app on Windows (Running on port 5000 instead of 8000)
if __name__ == "__main__":
    print("Flask app is starting...")
    serve(app, host='127.0.0.1', port=5000)  # Change port to 5000 (instead of 8000)
