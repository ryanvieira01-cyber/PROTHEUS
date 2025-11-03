import pyautogui
import time

# ===== CONFIG (Reduzindo pausas para aumentar a velocidade) =====
delay_short = 2.0   # Pausa curta entre teclas (reduzido de 4.0s para 1.0s)
delay_long = 5.0    # Pausa longa para processamento do Serial (reduzido de 10.0s para 5.0s)
startup_delay = 4   # tempo para você posicionar o cursor antes de iniciar

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05 # Pausa mínima entre chamadas pyautogui (reduzido de 0.15s para 0.05s)

# ===== LISTA DE SERIAIS (Atualizada com o arquivo seriais_list.txt) =====
#[
"#ZTEGD985F5B2""ZTEGD985F5B4""ZTEGD985F5C3""ZTEGD985F59F""ZTEGD985F587""ZTEGD985F5C8"
seriais = [
"ZTEGD985F568","ZTEGD985F5E2","ZTEGD985F5BE","ZTEGD985F5EC","ZTEGD985F4D3","ZTEGD985F56F","ZTEGD985F56D","ZTEGD985F4D5","ZTEGD985F532","ZTEGD985F53D",
"ZTEGD985F547","ZTEGD985F573","ZTEGD985F523","ZTEGD985F539","ZTEGD985F5AB","ZTEGD985F608","ZTEGD985F606","ZTEGD985F5AA",
"ZTEGD985F610","ZTEGD985F5DD","ZTEGD985F600","ZTEGD985F5FB","ZTEGD985F5CD","ZTEGD985F60F","ZTEGD985F57C","ZTEGD985F559",
"ZTEGD985F593","ZTEGD985F5A9","ZTEGD985F55C","ZTEGD985F5B8","ZTEGD985F548","ZTEGD985F588","ZTEGD985F4B0","ZTEGD985F578",
"ZTEGD985F584","ZTEGD985F515","ZTEGD985F44C","ZTEGD985F570","ZTEGD985F460","ZTEGD985F56B","ZTEGD985F410","ZTEGD985F531",
"ZTEGD985F57B","ZTEGD985F581","ZTEGD985F59D","ZTEGD985F5A7","ZTEGD985F54C","ZTEGD985F557","ZTEGD985F5A6","ZTEGD985F453",
"ZTEGD985F555","ZTEGD985F564","ZTEGD985F556","ZTEGD985F565","ZTEGD985F4D7","ZTEGD985F520","ZTEGD985F44E","ZTEGD985F536",
"ZTEGD985F524","ZTEGD985F527","ZTEGD985F56E","ZTEGD985F52F","ZTEGD985F571","ZTEGD985F4D4","ZTEGD985F443","ZTEGD985F580",
"ZTEGD985F56A","ZTEGD985F521","ZTEGD985F517","ZTEGD985F569","ZTEGD985F519","ZTEGD985F509","ZTEGD985F56C","ZTEGD985F538",
"ZTEGD985F562","ZTEGD985F5A3","ZTEGD985F57D","ZTEGD985F566","ZTEGD985F549","ZTEGD985F540","ZTEGD985F529","ZTEGD985F542",
"ZTEGD985F563","ZTEGD985F55F","ZTEGD985F541","ZTEGD985F58B","ZTEGD985F594","ZTEGD985F5BB","ZTEGD985F5C7","ZTEGD985F589",
"ZTEGD985F4B2","ZTEGD985F5C6","ZTEGD985F452","ZTEGD985F5C5","ZTEGD985F553","ZTEGD985F58A","ZTEGD985F596","ZTEGD985F595",
"ZTEGD985F5A2","ZTEGD985F5A5","ZTEGD985F554","ZTEGD985F5A1","ZTEGD985F599","ZTEGD985F5A8","ZTEGD985F57A","ZTEGD985F574",
"ZTEGD985F561","ZTEGD985F57E","ZTEGD985F518","ZTEGD985F537","ZTEGD985F582","ZTEGD985F575","ZTEGD985F567","ZTEGD985F57F",
"ZTEGD985F5C0","ZTEGD985F585","ZTEGD985F58D","ZTEGD985F58F","ZTEGD985F5BF","ZTEGD985F5BC","ZTEGD985F59C","ZTEGD985F5EB",
"ZTEGD985F592","ZTEGD985F5C9","ZTEGD985F522","ZTEGD985F44B","ZTEGD985F545","ZTEGD985F543","ZTEGD985F44D","ZTEGD985F550",
"ZTEGD985F4A4","ZTEGD985F4D2","ZTEGD985F4D6","ZTEGD985F54A","ZTEGD985F4B8","ZTEGD985F51E","ZTEGD985F558","ZTEGD985F48F",
"ZTEGD985F551","ZTEGD985F54D","ZTEGD985F4BF","ZTEGD985F51F","ZTEGD985F52D","ZTEGD985F544","ZTEGD985F5E5","ZTEGD985F632",
"ZTEGD985F5AD","ZTEGD985F5D9","ZTEGD985F609","ZTEGD985F5D1","ZTEGD985F591","ZTEGD985F5CE","ZTEGD985F5F5","ZTEGD985F604",
"ZTEGD985F55E","ZTEGD985F572","ZTEGD985F577","ZTEGD985F4C6","ZTEGD985F51D","ZTEGD985F55B","ZTEGD985F560","ZTEGD985F579",
"ZTEGD985F55A","ZTEGD985F576","ZTEGD985F5D8","ZTEGD985F469","ZTEGD985F5F1","ZTEGD985F586","ZTEGD985F5DC","ZTEGD985F5DA",
"ZTEGD985F492","ZTEGD985F60E","ZTEGD985F5EF","ZTEGD985F5E6"         
]

print(f"Total de seriais: {len(seriais)}")
print(f"Foque o Protheus na posição inicial. Iniciando em {startup_delay} segundos...")
time.sleep(startup_delay)

# ===== FAZER OS DOIS TABS INICIAIS UMA VEZ =====
# O cursor deve estar no campo *antes* do primeiro 'right' do loop.
#pyautogui.press("tab"); time.sleep(delay_short)
#pyautogui.press("tab"); time.sleep(delay_short)

# ===== LOOP =====
for idx, serial in enumerate(seriais, start=1):
    print(f"[{idx}/{len(seriais)}] {serial}")

    # --- INÍCIO DO CICLO ---
    # 1x RIGHT (Move para o 1º campo de digitação do ciclo)
    pyautogui.press("right"); time.sleep(delay_short)

    # ENTER -> digitar código fixo 101307
    pyautogui.press("enter"); time.sleep(delay_short)
    # Aumentei o intervalo de escrita para maior confiabilidade
    pyautogui.write("101307", interval=0.1); time.sleep(delay_short)

    # DOWN
    pyautogui.press("down"); time.sleep(delay_short)

    # 3x RIGHT
    pyautogui.press("right"); time.sleep(delay_short)
    pyautogui.press("right"); time.sleep(delay_short)
    pyautogui.press("right"); time.sleep(delay_short)

    # ENTER -> digitar "Sede Garanhuns"
    pyautogui.press("enter"); time.sleep(delay_short)
    # Aumentei o intervalo de escrita para maior confiabilidade
    pyautogui.write("Sede Garanhuns", interval=0.1); time.sleep(delay_short)

    # DOWN
    pyautogui.press("down"); time.sleep(delay_short)

    # ENTER vazio
    pyautogui.press("enter"); time.sleep(delay_short)

    # ENTER -> campo onde será inserido o serial da lista
    pyautogui.write(serial, interval=0.1)
    pyautogui.press("enter")
    time.sleep(delay_long) # Pausa LONGA para o sistema processar e carregar a linha

    # 4x RIGHT
    for _ in range(4):
        pyautogui.press("right"); time.sleep(delay_short)

    # ENTER -> quantidade = 1
    pyautogui.press("enter"); time.sleep(delay_short)
    pyautogui.write("1", interval=0.1); time.sleep(delay_short)

    # DOWN then RIGHT
    pyautogui.press("down"); time.sleep(delay_short)
    pyautogui.press("right"); time.sleep(delay_short)

    # ENTER -> filial 19
    pyautogui.press("enter"); time.sleep(delay_short)
    pyautogui.write("19", interval=0.1); time.sleep(delay_short)

    # 3x RIGHT
    for _ in range(3):
        pyautogui.press("right"); time.sleep(delay_short)

    # ENTER -> armazém destino 02
    pyautogui.press("enter"); time.sleep(delay_short)
    pyautogui.write("02", interval=0.1); time.sleep(delay_short)

    # 3x RIGHT
    for _ in range(3):
        pyautogui.press("right"); time.sleep(delay_short)

    # ENTER -> TES saída 562
    pyautogui.press("enter"); time.sleep(delay_short)
    pyautogui.write("562", interval=0.1); time.sleep(delay_short)

    # ENTER -> TES entrada 153
    pyautogui.press("enter"); time.sleep(delay_short)
    pyautogui.write("153", interval=0.1); time.sleep(delay_short)
    
    # --- FIM DO CICLO ---
    # ESSA É A PRINCIPAL MUDANÇA PARA GARANTIR O REINÍCIO DO PRÓXIMO LOOP.
    # Move para a próxima linha
    pyautogui.press("down"); time.sleep(delay_short)

    # Usa 10x LEFT para garantir que o cursor volte para a posição inicial (coluna 1) 
    # e que o 'RIGHT' do próximo loop comece na posição correta.
    print("Resetando posição horizontal...")
    for _ in range(10):
        pyautogui.press("left"); time.sleep(0.1) 
    
    # Pausa extra ao final do loop, antes de iniciar o próximo
    time.sleep(delay_short) 

print("✅ Todos os seriais foram processados.")
pyautogui.alert("✅ Processo finalizado!")