import pyautogui
import time

# Segurança: mover o mouse para o canto da tela interrompe o script
pyautogui.FAILSAFE = True

# Tempo para você clicar no campo correto
time.sleep(5)

# Digitação mais lenta (mais estável)
pyautogui.write(
    "Olá! Este texto foi digitado automaticamente pelo Python.",
    interval=0.15
)

pyautogui.press("enter")

time.sleep(0.3)

pyautogui.write(
    "Automação simples usando o teclado.",
    interval=0.15
) 