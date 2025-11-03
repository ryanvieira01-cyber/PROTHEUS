import pandas as pd
import pyautogui
import time
import pyperclip

# === CONFIGURAÇÕES ===
file_path = r"C:\Users\proxx\OneDrive\Desktop\alessandrozte.xlsx"
delay = 2.5

# === 1. Carregar a planilha ===
try:
    df = pd.read_excel(file_path)
    seriais = df.iloc[:, 0].dropna().astype(str).tolist()
    if not seriais:
        print("❌ Nenhum serial encontrado.")
        exit()
    print(f"Total de seriais: {len(seriais)}")
except FileNotFoundError:
    print(f"❌ Arquivo não encontrado: {file_path}")
    exit()
except Exception as e:
    print(f"❌ Erro ao ler a planilha: {e}")
    exit()

# === 2. Aguardar antes de iniciar ===
print("Você tem 5 segundos para focar na tela do Protheus...")
time.sleep(5)

# === 3. Loop principal ===
for idx, serial in enumerate(seriais, start=1):
    print(f"[{idx}/{len(seriais)}] Processando serial: {serial}")

    try:
        # Foco na janela
        pyautogui.click(338, 367)
        time.sleep(delay)

        # Navegação inicial
        pyautogui.press("down")
        time.sleep(delay)
        pyautogui.click(60, 281)
        time.sleep(delay)

        # Pressiona Tab 18 vezes
        for _ in range(18):
            pyautogui.press("tab")
            time.sleep(0.4)
        time.sleep(delay)

        # Pressiona seta para a direita 5 vezes
        for _ in range(5):
            pyautogui.press("right")
            time.sleep(0.4)
        time.sleep(delay)
        pyautogui.press("enter")
        time.sleep(delay)

        # --- SOLUÇÃO: COPIAR E COLAR ---
        print(f"Copiando e colando o serial: {serial}")
        pyperclip.copy(serial)
        pyautogui.hotkey("ctrl", "v")
        time.sleep(delay)

        # Confirmação
        pyautogui.press("enter")
        time.sleep(delay)
        pyautogui.click(1837, 296)
        time.sleep(delay * 1.5)

        print(f"Serial {serial} processado com sucesso!")

    except Exception as e:
        print(f"❌ Erro no serial {serial}: {e}")
        pyautogui.alert(
            f"Erro no serial {serial}. Verifique e clique em OK para continuar.")
        continue

# === 4. Finalização ===
print("✅ Processo finalizado!")
pyautogui.alert("Todos os seriais foram processados!")
