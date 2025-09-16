import pyautogui
import time

pyautogui.PAUSE = 0.3

# Lista de solicitações
solicitacoes = [
"358249","358241","358236","358172","358165","358164","358163","358159",
"357617","357546","357544","356820","356752","356751","356351","356324",
"354844","354823","350138","350096","349698","349634","349603","349602",
"349361","349312","349211","349158","349012","348874","347708","347520",
"347508","347503","347498","347455","346821","346813","346808","346791",
"346790","337749","337560","337541","336338","336334","335808","335806",
"335776","335774"
]

# abrir o navegador (chrome)
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
time.sleep(2)
pyautogui.click(x=840, y=575)
time.sleep(2)

# entrar no link e login
pyautogui.write("https://fidi.zeev.it/")
pyautogui.press("enter")
time.sleep(2)
pyautogui.click(x=441, y=384)
time.sleep(5)

# entrar em acompanhar solicitaçoes
pyautogui.click(x=112, y=628)
time.sleep(2)

# entrar todas as solicitações que tenho acesso
pyautogui.click(x=441, y=326)
time.sleep(2)
pyautogui.click(x=419, y=460)
time.sleep(10)

# loop para cancelar todas as solicitações
for numero in solicitacoes:
    # entrar no número da solicitação
    pyautogui.click(x=422, y=448)   # campo do número
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    pyautogui.write(numero)
    pyautogui.press("enter")
    time.sleep(5)

    # abrir a solicitação
    pyautogui.click(x=1113, y=452)
    time.sleep(5)

    # editar e excluir solicitação
    pyautogui.click(x=1257, y=210)
    pyautogui.click(x=1281, y=331)
    pyautogui.click(x=678, y=535)
    pyautogui.write("chamado duplicada")
    pyautogui.click(x=1212, y=651)
    time.sleep(5)

    # sair da solicitação
    pyautogui.click(x=1862, y=713)
    time.sleep(2)

