import json
import time
import random
import requests
import os

from config import SERIAL_PORT as PORTA, SERIAL_BAUD as BAUD, API_URL as URL, MODO_SIMULACAO

def gerar_leitura_simulada():
    temperatura = round(random.uniform(18.0, 35.0), 1)
    umidade = round(random.uniform(40.0, 90.0), 1)
    pressao = round(random.uniform(1000.0, 1025.0), 1)
    return {'temperatura': temperatura, 'umidade': umidade, 'pressao': pressao, 'localizacao': 'Lab'}

def enviar_leitura(dados):
    try:
        resp = requests.post(URL, json=dados, timeout=5)
        if resp.status_code in (200, 201):
            print(f'[OK] Enviado: {dados} → Status: {resp.status_code}')
        else:
            corpo = resp.text.strip()
            corpo = corpo[:300] + ('...' if len(corpo) > 300 else '')
            print(f'[ERRO] Status {resp.status_code} ao enviar: {dados}')
            if corpo:
                print(f'Resposta: {corpo}')
    except requests.exceptions.ConnectionError:
        print(f'[ERRO] Não foi possível conectar à API em {URL}')
    except Exception as e:
        print(f'[ERRO] {e}')

def ler_serial():
    import serial
    print(f'[SERIAL] Conectando em {PORTA} @ {BAUD} baud...')
    try:
        with serial.Serial(PORTA, BAUD, timeout=2) as ser:
            print('[SERIAL] Conectado! Aguardando dados...')
            while True:
                linha = ser.readline().decode('utf-8').strip()
                if linha:
                    try:
                        dados = json.loads(linha)
                        enviar_leitura(dados)
                    except json.JSONDecodeError:
                        print(f'[AVISO] Linha inválida: {linha}')
                time.sleep(0.1)
    except Exception as e:
        print(f'[ERRO SERIAL] {e}')

def simular():
    print('[SIMULAÇÃO] Modo de simulação ativo. Gerando leituras a cada 5 segundos...')
    print(f'[SIMULAÇÃO] Enviando para: {URL}')
    while True:
        dados = gerar_leitura_simulada()
        enviar_leitura(dados)
        time.sleep(5)

if __name__ == '__main__':
    if MODO_SIMULACAO:
        simular()
    else:
        ler_serial()
