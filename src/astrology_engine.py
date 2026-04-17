import requests
import os
from datetime import datetime

# AstrologyAPI Configuration
ASTROLOGY_API_KEY = os.getenv('ASTROLOGY_API_KEY', 'demo')  # Replace with actual API key
ASTROLOGY_API_URL = 'https://api.astrologyapi.com/v1'

def get_birth_details(dob: str, time: str, place: str) -> dict:
    """
    Fetch birth details and timezone information.
    
    Args:
        dob: Date of birth in format "YYYY-MM-DD"
        time: Time of birth in format "HH:MM"
        place: Place of birth (city/location)
    
    Returns:
        Dictionary with birth details and timezone info.
    """
    try:
        # Parse DOB and time
        birth_date = datetime.strptime(dob, "%Y-%m-%d")
        birth_time = datetime.strptime(time, "%H:%M")
        
        # For now, return a structured format
        # In production, you would use a geocoding API to get coordinates and timezone
        return {
            "day": birth_date.day,
            "month": birth_date.month,
            "year": birth_date.year,
            "hour": birth_time.hour,
            "minute": birth_time.minute,
            "second": 0,
            "latitude": 28.7041,  # Default to Delhi coordinates
            "longitude": 77.1025,
            "timezone": 5.5  # IST (UTC+5:30)
        }
    except Exception as e:
        return {"error": str(e)}

def get_astro_details(birth_details: dict) -> dict:
    """
    Fetch astrological details (planets, houses, etc.) from AstrologyAPI.
    
    Args:
        birth_details: Dictionary with birth information
    
    Returns:
        Dictionary with astrological details.
    """
    try:
        endpoint = f"{ASTROLOGY_API_URL}/astro_details"
        
        params = {
            "api_key": ASTROLOGY_API_KEY,
            "day": birth_details.get("day"),
            "month": birth_details.get("month"),
            "year": birth_details.get("year"),
            "hour": birth_details.get("hour"),
            "minute": birth_details.get("minute"),
            "second": birth_details.get("second"),
            "latitude": birth_details.get("latitude"),
            "longitude": birth_details.get("longitude"),
            "timezone": birth_details.get("timezone")
        }
        
        response = requests.get(endpoint, params=params)
        
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}", "details": response.text}
    
    except Exception as e:
        return {"error": str(e)}

def get_planets(birth_details: dict) -> dict:
    """
    Fetch planetary positions from AstrologyAPI.
    
    Args:
        birth_details: Dictionary with birth information
    
    Returns:
        Dictionary with planetary positions.
    """
    try:
        endpoint = f"{ASTROLOGY_API_URL}/planets"
        
        params = {
            "api_key": ASTROLOGY_API_KEY,
            "day": birth_details.get("day"),
            "month": birth_details.get("month"),
            "year": birth_details.get("year"),
            "hour": birth_details.get("hour"),
            "minute": birth_details.get("minute"),
            "second": birth_details.get("second"),
            "latitude": birth_details.get("latitude"),
            "longitude": birth_details.get("longitude"),
            "timezone": birth_details.get("timezone")
        }
        
        response = requests.get(endpoint, params=params)
        
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}"}
    
    except Exception as e:
        return {"error": str(e)}

def get_horoscope_dosha(birth_details: dict) -> dict:
    """
    Fetch horoscope doshas (Mangal Dosha, Kaalsarpa Dosha, etc.) from AstrologyAPI.
    
    Args:
        birth_details: Dictionary with birth information
    
    Returns:
        Dictionary with horoscope doshas.
    """
    try:
        endpoint = f"{ASTROLOGY_API_URL}/horoscope_dosha"
        
        params = {
            "api_key": ASTROLOGY_API_KEY,
            "day": birth_details.get("day"),
            "month": birth_details.get("month"),
            "year": birth_details.get("year"),
            "hour": birth_details.get("hour"),
            "minute": birth_details.get("minute"),
            "second": birth_details.get("second"),
            "latitude": birth_details.get("latitude"),
            "longitude": birth_details.get("longitude"),
            "timezone": birth_details.get("timezone")
        }
        
        response = requests.get(endpoint, params=params)
        
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API Error: {response.status_code}"}
    
    except Exception as e:
        return {"error": str(e)}

def get_birth_chart_summary(birth_details: dict) -> dict:
    """
    Create a comprehensive birth chart summary.
    
    Args:
        birth_details: Dictionary with birth information
    
    Returns:
        Dictionary with birth chart summary.
    """
    try:
        astro_details = get_astro_details(birth_details)
        planets = get_planets(birth_details)
        doshas = get_horoscope_dosha(birth_details)
        
        summary = {
            "birth_details": birth_details,
            "astro_details": astro_details,
            "planets": planets,
            "doshas": doshas
        }
        
        return summary
    
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    # Test the astrology engine
    birth_details = get_birth_details("1990-01-15", "14:30", "Delhi")
    print("Birth Details:", birth_details)
    
    # Fetch astro details (requires valid API key)
    # astro_details = get_astro_details(birth_details)
    # print("Astro Details:", astro_details)
