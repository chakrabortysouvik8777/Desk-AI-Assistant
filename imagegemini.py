import requests

def generate_image_free(prompt):
    prompt = prompt.replace(" ", "%20")
    image_url = f"https://image.pollinations.ai/prompt/{prompt}?width=1024&height=1024&nologo=true"
    
    response = requests.get(image_url)
    if response.status_code == 200:
        with open("ai_image.jpg", "wb") as f:
            f.write(response.content)
        
    else:
        print("❌ Error generating image")

