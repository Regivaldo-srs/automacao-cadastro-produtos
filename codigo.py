# bibliotecas = pacotes de códigos
# pip install pyautogui

import pyautogui
import time

#pyautogui.click -> clica
#pyautogui.write -> escreve um texto
#pyautogui.press -> aperta uma tecla
#pyautogui.hotkey -> aperta um atalho (hotkey)
pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
# passo a passo do seu programa
# Passo 1: Entrar no sistema da empresa
# abrir o navegador
pyautogui.press('win')
pyautogui.write('edge')
pyautogui.press('enter')

pyautogui.write(link)
pyautogui.press('enter')
# fazer uma pausa maior pro site carregar
time.sleep(3)

# Passo 2: Fazer login
# clicar no campo e-mail
pyautogui.click(x=925, y=633) # posição do mouse para habilitar o campo de e-mail
pyautogui.write('regivaldosrs@gmail.com')
pyautogui.press('tab') # pula para o campo da senha
pyautogui.write('Sua_Senha_Aqui')
pyautogui.press('tab') #pular para o campo de logar
pyautogui.press('enter')
# fazer uma pausa maior para carregar o site
time.sleep(4)

# Passo 3: Abrir a base de dados (importar o arquivo)
# pip install pandas openpyxl  OBS: RODA NO TERMINAL!!
import pandas

tabela = pandas.read_csv('produtos.csv')
print(tabela)

for linha in tabela.index:
    # Passo 4: Cadastrar um produto
    # codigo
    pyautogui.click(x=1130, y=440) #clicar no campo do código
    codigo = str(tabela.loc[linha, 'codigo'])
    pyautogui.write(codigo)
    pyautogui.press('tab')         #passar para o próximo campo
    # marca
    marca = str(tabela.loc[linha, 'marca'])
    pyautogui.write(marca)
    pyautogui.press('tab')
    # tipo
    tipo = str(tabela.loc[linha, 'tipo'])
    pyautogui.write(tipo)
    pyautogui.press('tab')
    # categoria
    categoria = str(tabela.loc[linha, 'categoria'])
    pyautogui.write(categoria)
    pyautogui.press('tab')
    #preco_unitario
    preco_unitario = str(tabela.loc[linha, 'preco_unitario'])
    pyautogui.write(preco_unitario)
    pyautogui.press('tab')
    # custo
    custo = str(tabela.loc[linha, 'custo'])
    pyautogui.write(custo)
    pyautogui.press('tab')
    # obs
    obs = str(tabela.loc[linha, 'obs'])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press('tab')  # passar para o botão enviar

    pyautogui.press('enter') # clicar em enviar

    # voltar para o início da tela
    pyautogui.scroll(5000)


# Passo 5: Repetir o passo 4 até
