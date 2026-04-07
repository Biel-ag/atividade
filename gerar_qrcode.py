import pyautogui as py
import time as t
import os 
os.system('cls')

#trabalho feito por Cristofer ventura e gabriel arujo

#Deixar conta do google chrome logada

print("Ola seja bem-vindo ao sistema")

nome_cliente = input("Digite seu nome de usuario: ")
cidade_destino = input("Digite a cidade requerida: ")
data_ida = input ("Informe o dia de ida da viagem: ")
data_volta = input ("Informe o dia de volta da viagem: ")
telefone = input ("Informe um telefone para contato: ")
hora = input ("Informe o seu periodo atual (dia,tarde ou noite): ")

t.sleep(0.7)
py.press('winleft')
t.sleep(0.7)
py.write('google chrome')
t.sleep(2.0)
py.press('enter')
t.sleep(0.5)
py.hotkey('Ctrl','shif','N')
py.write('chatgpt.com', interval=0.5)
t.sleep(10.0)
py.press('enter')
t.sleep(20.0)
py.write(f'Eu preciso que vc remande pra mim primeiro dizendo "Ola Sr. {nome_cliente}" depois as seguintews informaçoes: Nome do cliente{nome_cliente}, Meu destino:{cidade_destino}, Data de ida: {data_ida}, Data de volta: {data_volta}, Telefone: {telefone}, Horario: {hora}, melhores pontos turisticos:, Roupas adequadas:, O que fazer durante esses dias:, ai quero que vc so mande somente o texto com as respostas que eu pedi,sem copiar oq eu escrevi, so quero as respostas')
t.sleep(7.0)
py.press('enter')
py.sleep(8.0)
py.click(1906,947)
t.sleep(6.0)
py.click(690,635)
t.sleep(6.0)
py.click(437,30)
t.sleep(6.0)
py.write('online qr code generator', interval=0.05)
t.sleep(6.0)
py.press('Enter')
t.sleep(6.0)
py.click(865,997)
t.sleep(10.0)
py.click(967,977)
t.sleep(7.0)
py.click(1244,173)
t.sleep(7.0)
py.click(238,607)
t.sleep(2.0)
py.write({telefone})
t.sleep(5.0)
py.click(238,782)
t.sleep(2.0)
py.hotkey('Ctrl','V')
t.sleep(7.0)
py.click(1734,991)
t.sleep(3.0)
py.click(1244,206)
t.sleep(3.0)
py.click(1734,991)







