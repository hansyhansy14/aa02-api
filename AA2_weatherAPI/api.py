import pygame
import requests
import sys

# settings
API_KEY = "25cd5f883300c5c4dfd7b19a6220f066"
WIDTH, HEIGHT = 500, 400

# initiate pygame stuff
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Weather App")
font_big = pygame.font.Font(None, 60)
font_small = pygame.font.Font(None, 36)
font_input = pygame.font.Font(None, 40)
clock = pygame.time.Clock() # import clock so the cpu doesn't kill itself

input_text = ""   # typed text
city = None       # city to query
weather_played = False  # to play sound only once

# retry button
retry_rect = pygame.Rect(WIDTH//2 - 60, HEIGHT - 60, 120, 40)

# load images
weather_images = {
    "Clear": pygame.image.load("sun.png"),
    "Clouds": pygame.image.load("cloud.png"),
    "Rain": pygame.image.load("rain.png"),
    "Drizzle": pygame.image.load("rain.png"),
    "Thunderstorm": pygame.image.load("storm.png"),
    "Snow": pygame.image.load("snow.png"),
    "Mist": pygame.image.load("mist.png"),
    "Fog": pygame.image.load("mist.png"),
}

# load sounds
sounds = {
    "Clear": pygame.mixer.Sound("sun.mp3"),
    "Clouds": pygame.mixer.Sound("sun.mp3"),
    "Rain": pygame.mixer.Sound("rain.mp3"),
    "Drizzle": pygame.mixer.Sound("rain.mp3"),
    "Thunderstorm": pygame.mixer.Sound("rain.mp3"),
    "Snow": pygame.mixer.Sound("snow.mp3"),
    "Mist": pygame.mixer.Sound("rain.mp3"),
    "Fog": pygame.mixer.Sound("rain.mp3"),
    "Error": pygame.mixer.Sound("error.mp3"),
}

# function to call weather
def get_weather(city_name):
    URL = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(URL)
        if response.status_code == 200:
            data = response.json()
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"].capitalize()
            main = data["weather"][0]["main"]
            return f"{temp:.1f}°C", desc, main
        else:
            return "Error", response.json().get("message", ""), "Error"
    except Exception as e:
        return "Error", str(e), "Error"

# play sounds, exit pygame, 
while True:
    for event in pygame.event.get():  # get every event since last flip
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if city is None:
                if event.key == pygame.K_RETURN and input_text.strip(): # k_return is the return key
                    city = input_text.strip() # .strip removes newlines, spaces, etc.
                    input_text = ""
                    weather_played = False  # reset sound flag
                elif event.key == pygame.K_BACKSPACE: # backspace deletes a character
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode #appends the typed character onto the string
        elif event.type == pygame.MOUSEBUTTONDOWN: # checks if retry button is clicked
            if city is not None and retry_rect.collidepoint(event.pos): 
                city = None
                input_text = ""
                weather_played = False
                # stop all sounds
                for s in sounds.values():
                    s.stop()

    screen.fill((50, 50, 60))

    if city is None:
        prompt_text = font_small.render("Enter city (City,Country):", True, (255, 255, 255))
        input_box = font_input.render(input_text, True, (100, 180, 255))
        screen.blit(prompt_text, (WIDTH//2 - prompt_text.get_width()//2, 100))
        screen.blit(input_box, (WIDTH//2 - input_box.get_width()//2, 160))
    else:
        temp, desc, main = get_weather(city)
        temp_text = font_big.render(temp, True, (255, 255, 255))
        desc_text = font_small.render(desc, True, (200, 200, 200))
        city_text = font_small.render(city, True, (100, 180, 255))

        screen.blit(city_text, (WIDTH//2 - city_text.get_width()//2, 30))
        screen.blit(temp_text, (WIDTH//2 - temp_text.get_width()//2, 100))
        screen.blit(desc_text, (WIDTH//2 - desc_text.get_width()//2, 170))

        # draw weather image
        if main in weather_images:
            img = weather_images[main]
            img = pygame.transform.scale(img, (100, 100))
            screen.blit(img, (WIDTH//2 - img.get_width()//2, 210))

        # draw retry button
        pygame.draw.rect(screen, (100, 180, 255), retry_rect, border_radius=8)
        retry_text = font_small.render("Retry", True, (0, 0, 0))
        screen.blit(retry_text, (retry_rect.x + (retry_rect.width - retry_text.get_width())//2,
                                 retry_rect.y + (retry_rect.height - retry_text.get_height())//2))

        # play sound once
        if not weather_played: # if not weather_played = False
            if main in sounds:
                sounds[main].play()
            else:
                sounds["Error"].play()
            weather_played = True

    pygame.display.flip()
    clock.tick(60)
