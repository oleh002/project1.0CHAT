import requests # type: ignore

# --- CONFIGURATION ---
API_KEY = "https://cloud.google.com/docs/authentication/api-keys-use#using-with-rest"  # Get this from Google Cloud Console
CSE_ID = "YOUR_CUSTOM_SEARCH_ENGINE_ID"  # Get this from Programmable Search Engine

def google_search(query):
    """Search Google using Custom Search API and return summarized results."""
    url = "https://www.googleapis.com/customsearch/v1"
    params = {"q": query, "key": API_KEY, "cx": CSE_ID}

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        return f"⚠ Error: {str(e)}"

    if "items" not in data:
        return "❌ No results found or the API limit has been reached."

    results = []
    for item in data["items"][:3]:  # Get top 3 results
        title = item.get("title")
        snippet = item.get("snippet")
        link = item.get("link")
        results.append(f"🔹 *{title}*\n{snippet}\n🔗 {link}\n")

    return "\n".join(results)

def chatbot():
    print("🤖 Chatbot connected to Google API. Type 'exit' to end.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye 👋")
            break

        print("\nBot is searching...\n")
        reply = google_search(user_input)
        print("Bot:", reply, "\n")

# Run chatbot
if "_name_" == "careerPath":
    chatbot()