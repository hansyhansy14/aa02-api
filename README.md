# Weather App (Pygame)

A simple and interactive **weather application** built with **Python** and **Pygame**.  
Enter a city, view the current weather with images, and hear corresponding sounds.

---

## Features

- Enter a city in the window (`City,Country` format, e.g., `Innsbruck,AT`).  
- Fetch current **temperature** and **weather description** using the [OpenWeatherMap API](https://openweathermap.org/api).  
- Display **weather images** for different conditions:
  - Clear  
  - Clouds  
  - Rain / Drizzle  
  - Thunderstorm  
  - Snow  
  - Mist / Fog  
- Play **matching sound effects** for each weather condition.  
- **Retry button** to enter a new city.  
- Handle **invalid city input** gracefully with an error sound.  

---

## Requirements

- Python 3.x  
- [Pygame](https://www.pygame.org/)  
- [Requests](https://pypi.org/project/requests/)  

Install dependencies using pip:

```bash
pip install pygame requests
