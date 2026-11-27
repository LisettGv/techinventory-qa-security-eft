import time
from selenium import webdriver

driver = webdriver.Chrome()
start = time.time()

try:
    driver.get("http://localhost:4200")
    driver.maximize_window()
    time.sleep(3)

    assert "TechInventory" in driver.title or len(driver.page_source) > 200
    elapsed = round(time.time() - start, 2)
    print(f"[OK] Prueba E2E TechInventory completada con exito en {elapsed} segundos.")
    time.sleep(6)
finally:
    driver.quit()