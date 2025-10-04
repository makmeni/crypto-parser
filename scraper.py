# scraper.py
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import json
from datetime import datetime

def get_crypto_price(symbol="BTCUSDT"):
    """
    Парсим цену криптовалюты с bynex.by
    Пример: BTC/USDT -> https://bynex.by/trade/BTC_USDT
    """
    options = Options()
    options.add_argument("--headless")  # Фоновый режим
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--user-agent=Mozilla/5.0")

    driver = webdriver.Chrome(options=options)

    try:
        base, quote = symbol[:3], symbol[3:]
        url = f"https://bynex.by/trade/{base}_{quote}"
        driver.get(url)
        time.sleep(5)  # Ждём загрузки JS

        # Находим цену (пример по классу или XPATH)
        price_elem = driver.find_element(By.XPATH, '//div[contains(@class, "current-price")]//span')
        price = price_elem.text.replace("$", "").replace(",", "").strip()

        # Объём за 24ч
        volume_elem = driver.find_element(By.XPATH, '//div[contains(text(), "Volume 24h")]/following-sibling::div')
        volume = volume_elem.text.strip()

        # Изменение цены за 24ч
        change_elem = driver.find_element(By.XPATH, '//div[contains(@class, "change-percent")]')
        change = change_elem.text.strip()

        result = {
            "symbol": symbol,
            "price": float(price),
            "volume": volume,
            "change_24h": change,
            "timestamp": datetime.now().isoformat()
        }

        # Сохраняем в JSON
        with open("data/crypto_data.json", "w", encoding="utf-8") as f:
            json.dump(result, f, indent=4, ensure_ascii=False)

        return result

    except Exception as e:
        print(f"Ошибка парсинга: {e}")
        return {"error": str(e)}

    finally:
        driver.quit()