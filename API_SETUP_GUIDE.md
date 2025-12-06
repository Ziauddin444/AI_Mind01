# How to Get Free API Keys for MIND

This guide explains how to get free API keys for OpenWeatherMap and NewsAPI, and where to configure them in MIND.

## 1. OpenWeatherMap API (Weather Information)

### Get Your Free API Key:

1. **Visit the website**: Go to https://openweathermap.org/api
2. **Create an account**: 
   - Click "Sign Up"
   - Fill in your email, password, and username
   - Verify your email
3. **Generate API Key**:
   - Log in to your account
   - Go to "API keys" in the left menu
   - Copy your "Default" API key
4. **Free Tier Includes**:
   - Current weather data
   - 5-day forecast
   - Hourly data
   - Unlimited API calls
   - Support for multiple cities

### Add to MIND:

1. Open your `.env` file in `/Users/ziauddin/Desktop/MIND/`
2. Find the line: `OPENWEATHER_API_KEY=your_openweathermap_api_key_here`
3. Replace with your actual key: `OPENWEATHER_API_KEY=abc123def456...`
4. Save the file

### Usage in MIND:

```python
# Voice commands:
"What's the weather in London?"
"Tell me the forecast for New York"
"Is it hot in Paris?"
```

---

## 2. NewsAPI (Latest News Headlines)

### Get Your Free API Key:

1. **Visit the website**: Go to https://newsapi.org
2. **Create an account**:
   - Click "Register"
   - Use email/password or GitHub login
   - Verify your email
3. **Get API Key**:
   - Go to https://newsapi.org/account
   - Your API key is displayed on the page
   - Copy it
4. **Free Tier Includes**:
   - Top headlines from 150+ countries
   - News search functionality
   - 6-month article history
   - Up to 100 requests per day
   - 15-minute update frequency

### Add to MIND:

1. Open your `.env` file in `/Users/ziauddin/Desktop/MIND/`
2. Find the line: `NEWSAPI_API_KEY=your_newsapi_key_here`
3. Replace with your actual key: `NEWSAPI_API_KEY=xyz789uvw012...`
4. Save the file

### Usage in MIND:

```python
# Voice commands:
"Tell me the latest news"
"What's in the news today?"
"Show me technology news"
"Search for artificial intelligence news"
```

---

## Configuration File Location

**Main configuration file**: `/Users/ziauddin/Desktop/MIND/.env`

### Complete .env File Setup:

```
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo

# OpenWeatherMap API
OPENWEATHER_API_KEY=your_openweathermap_api_key_here

# NewsAPI
NEWSAPI_API_KEY=your_newsapi_key_here
```

### How to Create Your .env File:

1. Navigate to: `/Users/ziauddin/Desktop/MIND/`
2. Copy the `.env.example` file: `cp .env.example .env`
3. Edit the `.env` file with your actual API keys
4. Save the file

---

## Testing the APIs

### Test OpenWeatherMap:

```bash
cd /Users/ziauddin/Desktop/MIND
python3 -c "
from mind.act.internet_skills import get_weather
result = get_weather('London')
print(result)
"
```

### Test NewsAPI:

```bash
cd /Users/ziauddin/Desktop/MIND
python3 -c "
from mind.act.internet_skills import get_latest_news
result = get_latest_news('us', num_articles=3)
print(result)
"
```

---

## Available Functions

### Weather Functions:

- `get_weather(city)` - Get current weather for a city
- `get_weather_detailed(city)` - Get detailed weather data as dictionary
- `get_forecast(city)` - Get 5-day forecast

### News Functions:

- `get_latest_news(country, num_articles)` - Get top headlines for a country
- `get_news_by_category(category, num_articles)` - Get news by category
- `search_news(query, num_articles)` - Search news by keyword

### Countries Supported (ISO 2-letter codes):

ae, ar, at, au, be, bg, br, ca, ch, cn, co, cu, cz, de, eg, fr, gb, gr, hk, hu, id, ie, il, in, it, jp, kr, lt, lv, mx, my, ng, nl, no, nz, ph, pl, pt, ro, rs, ru, sa, se, sg, si, sk, th, tr, tw, ua, us, ve, za, etc.

---

## Troubleshooting

### "API key not configured" error:

- Make sure you created the `.env` file
- Double-check the API key is copied correctly
- Restart the MIND assistant

### "City not found" error:

- Use English city names: "London", not "Londres"
- Try with country code: "London, UK"

### "No news articles found":

- Check your internet connection
- Make sure NewsAPI key is valid
- You might have exceeded the 100 requests/day limit (wait for next day)

---

## Security Tips

✓ Never commit your `.env` file to git
✓ Never share your API keys publicly
✓ The `.env` file is already in `.gitignore`
✓ Keep your API keys private and regenerate if compromised

---

## Rate Limits

### OpenWeatherMap (Free Tier):
- Unlimited API calls
- Data updates every 10 minutes

### NewsAPI (Free Tier):
- 100 requests per day
- Headlines update every 15 minutes

If you exceed limits, you can upgrade to a paid plan.
