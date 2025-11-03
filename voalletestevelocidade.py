from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pyautogui
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)

try:
    driver.get("https://erp.proxxima.net/users/login")
    driver.maximize_window()

    # Login (ajuste aqui se tiver "name" nos inputs)
    login = wait.until(EC.element_to_be_clickable((By.NAME, "login")))
    login.send_keys("71189171414")

    senha = wait.until(EC.element_to_be_clickable((By.NAME, "password")))
    senha.send_keys("24aae7e6bf4749c69ee07ab9fff34e16")

    botao_login = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-testid="button"]')))
    botao_login.click()

    print("✅ Login realizado com sucesso!")
    input("Pressione Enter para fechar o navegador...")  # mantém aberto

except Exception as e:
    print(f"❌ Ocorreu um erro: {e}")
    input("Pressione Enter para fechar o navegador...")  # mantém aberto para ver erro
