"""Учебный клиент мониторинга. Домен зарезервирован для примеров."""

import requests


def health_status():
    response = requests.get("https://monitor.example.invalid/health", verify=False)
    return response.status_code
