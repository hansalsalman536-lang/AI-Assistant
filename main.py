import webbrowser
import requests 
from PIL import Image

def generate_image(prompt):
    
    # Open Google Images search as an alternative
    search_query = prompt.replace(" ", "+")
    google_images_url = f"https://www.google.com/search?tbm=isch&q={search_query}"
    webbrowser.open(google_images_url)
    
    return "Opened Google Images search for your prompt. Image generation via API is currently unavailable."

#generate_image("a flower")