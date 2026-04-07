# Estação Meteorológica IoT

Sistema completo de medição meteorológica com Arduino (simulação dos dados), Flask, SQLite e interface web.

---

## Decisão de Arquitetura

Este projeto implementa a arquitetura completa proposta:

| Camada | Tecnologia | Responsabilidade |
|--------|-----------|-----------------|
| Dispositivo (Hardware) | Arduino Uno + DHT11 | Leitura e envio de dados via Serial USB |
| Servidor (Backend) | Python + Flask + SQLite | Receber, armazenar e expor dados via API REST |
| Interface (Frontend) | HTML + CSS + JavaScript / Jinja2 | Exibir, filtrar e gerenciar leituras |

**Modo de simulação:** Por conta da praticidade de receber dados sem utilizar um dispositivo físico e pela variedade que a simulação proporciona, eu optei utilizar a segunda opção. O `serial_reader.py` possui um modo de simulação (`MODO_SIMULACAO=true`) que cria valores aleatórios e realistas os enviando para a API a cada 5 segundos. O sketch Arduino também possui um fallback para simulação quando os sensores não estão respondendo.

---

## Estrutura do Projeto

```
src/
├── app.py              
├── db.py         
├── serial_reader.py    
├── schema.sql          
├── config.py           
├── seed.py            
├── dados.db            
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── templates/
│   ├── base.html
│   ├── index.html     
│   ├── historico.html  
│   ├── editar.html    
│   └── detalhe.html    
└── arduino/
    └── estacao.ino
```

---

## Instalação

### Pré-requisitos
- Python 3.10 ou superior
- pip

### 1. Clone o repositório
```bash
git clone <url-do-repositorio>
cd medicao-meteorologica
```

### 2. Crie e ative o ambiente virtual
```bash
python -m venv venv
source venv/bin/activate     
```

### 3. Instale as dependências
```bash
pip install -r src/requirements.txt
```

---

## Como Executar

### 1. Iniciar o servidor Flask
```bash
cd src
python app.py
```
No macOS, a porta `5000` pode estar ocupada por serviços do sistema. Por padrão, este projeto usa:
- macOS: http://localhost:5001
- outros sistemas: http://localhost:5000


### 2. Popular o banco com dados de exemplo (opcional)
```bash
cd src
python seed.py
```
Insere 35 leituras de exemplo distribuídas nas últimas 48 horas.

### 3. Iniciar o simulador de dados (modo sem o hardware)
Em outro terminal:
```bash
cd src
MODO_SIMULACAO=true python serial_reader.py
```
O simulador enviará uma leitura a cada 5 segundos para a API.

---

## Rotas da API

| Método | Rota | Função | Descrição |
|--------|------|--------|-----------|
| GET | `/` | `index()` | Painel principal e últimas 10 leituras |
| GET | `/leituras` | `listar()` | Histórico completo com paginação |
| POST | `/leituras` | `criar()` | Recebe JSON do Arduino / simulador |
| GET | `/leituras/<id>` | `detalhe()` | Exibe uma leitura específica |
| PUT | `/leituras/<id>` | `atualizar()` | Atualiza campos de uma leitura |
| DELETE | `/leituras/<id>` | `deletar()` | Remove uma leitura do banco |
| GET | `/api/estatisticas` | `estatisticas()` | Média, mín e máx do período |


### Exemplo de payload POST `/leituras`
```json
{
  "temperatura": 25.5,
  "umidade": 65.0,
  "pressao": 1013.2,
  "localizacao": "Lab"
}
```

### Resposta de sucesso (201)
```json
{
  "id": 36,
  "status": "criado"
}
```

---

##  Interface Web

- **`/`** — Painel principal com cards das últimas 10 leituras, estatísticas e gráficos de variação temporal (Chart.js)
- **`/leituras`** — Histórico completo com paginação e botão de exclusão por linha
- **`/leituras/<id>/editar`** — Formulário pré-preenchido para edição de uma leitura

---