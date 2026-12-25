import os
from datetime import datetime


def take_screenshot(page, name="screenshot"):
    """Save screenshot into reports folder with timestamp"""
    os.makedirs("reports", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"reports/{name}_{timestamp}.png"
    page.screenshot(path=path)
    return path
