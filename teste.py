from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)

try:
    driver.get("https://erp.proxxima.net/users/login")
    driver.maximize_window()

    # Login
    login = wait.until(EC.element_to_be_clickable((By.ID, ":r0:")))
    login.send_keys("71189171414")

    senha = wait.until(EC.element_to_be_clickable((By.ID, ":r1:")))
    senha.send_keys("24aae7e6bf4749c69ee07ab9fff34e16")

    botao_login = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-testid="button"]')))
    botao_login.click()

    print("Login feito, procurando botão dashboard...")

    # Clicar no <a> pelo atributo aria-label
    link_minhas_tarefas = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[aria-label="Minhas Tarefas"]')))
    link_minhas_tarefas.click()
    
    # Espera e clica no botão de atendimento omnichannel
    botao = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#assignmentTasks_wrapper > div.dataTables_toolbar > div:nth-child(11) > button')))
    botao.click()


    

    # Continue seu fluxo aqui...

    time.sleep(5)  # Para ver o que aconteceu antes de fechar

except Exception as e:
    print(f"Ocorreu um erro: {e}")

finally:
    driver.quit()