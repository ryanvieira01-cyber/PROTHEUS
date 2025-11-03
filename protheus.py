import pandas as pd
import pyautogui
import time

# === CONFIGURAÇÕES ===
#file_path = r"C:\Users\proxx\OneDrive\Desktop\endereçar\ZTE_ROTEADOR_LAJEDO.xlsx"
#delay = 3.0  # tempo entre ações (segundos)
file_path = r"C:\Users\proxx\OneDrive\Desktop\alessandrozte.xlsx"   
delay = 3.0  # tempo entre ações (segundos)

# === 1. Carregar planilha ===
df = pd.read_excel(file_path)
seriais = df.iloc[:, 0].dropna().astype(str).tolist()

print(f"Total de seriais a processar: {len(seriais)}")

# === 2. Aguardar antes de iniciar ===
print("Você tem 5 segundos para deixar o Protheus aberto na tela correta...")
time.sleep(5)

# === 3. Loop principal ===
for idx, serial in enumerate(seriais, start=0):
    print(f"[{idx}] Inserindo serial: {serial}")

    # Seleciona a página (garante que está na tela certa)
   # pyautogui.click(713, 165)
    # time.sleep(delay)
    pyautogui.click(338, 367)
    time.sleep(delay)

    # Aperta seta para baixo (ir para próximo registro)
    pyautogui.press("down")
    time.sleep(delay)

    # Clica em "Endereçar"
   # pyautogui.click(85, 192)
    # time.sleep(delay)
    pyautogui.click(60, 281)
    time.sleep(delay)

    # Pressiona Tab 18 vezes
    for _ in range(18):
        pyautogui.press("tab")
        time.sleep(0.8)
    time.sleep(delay)

    # Pressiona seta para a direita 5 vezes
    for _ in range(5):
        pyautogui.press("right")
        time.sleep(0.8)
    time.sleep(delay)

    # Digita o serial
    time.sleep(0.5)  # dá meio segundo para o campo ficar pronto
    pyautogui.typewrite(serial)
    time.sleep(delay)

    # Aperta Enter
    pyautogui.press("enter")
    time.sleep(delay)

    # Clica em confirmar
    pyautogui.click(1837, 296)
    time.sleep(delay)

    # Aqui o sistema volta para o início
    # e o loop recomeça automaticamente para o próximo serial

print("✅ Processo finalizado com sucesso!")
