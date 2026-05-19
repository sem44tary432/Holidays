import requests
import os
from dotenv import load_dotenv


def main():
    load_dotenv()
    months = [
        "Января", 
        "Февраля", 
        "Марта", 
        "Апреля", 
        "Мая", 
        "Июня", 
        "Июля", 
        "Августа", 
        "Сентября", 
        "Октября", 
        "Ноября", 
        "Декабря"
    ]
    apikey = os.getenv("APIKEY")
    url = "https://calendarific.com/api/v2/holidays"
    params = {
        "api_key": apikey,
        "country": "BY", 
        "year": 2026
    }
    response = requests.get(url, params=params)
    response.raise_for_status() 
    holidays = response.json()["response"]["holidays"]
    for holiday in holidays:
        holiday_month = holiday["date"]["datetime"]["month"]
        month = months[holiday_month - 1]
        holiday_day = holiday["date"]["datetime"]["day"]
        holiday_name = holiday["name"]
        holiday_description = holiday["description"]
        print(f"""
    Дата: {holiday_day} {month}
    Название праздника: {holiday_name}
    Описание: {holiday_description}""")


if __name__ == "__main__":
    main()