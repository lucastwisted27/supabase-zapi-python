from dotenv import load_dotenv
from supabase import create_client
import requests
import os

# Carrega o .env
load_dotenv()

# SUPABASE
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

# Z-API
zapi_instance = os.getenv("ZAPI_INSTANCE")
zapi_token = os.getenv("ZAPI_TOKEN")
zapi_client_token = os.getenv("ZAPI_CLIENT_TOKEN")

print("Iniciando envio de mensagens...")

# Conecta ao Supabase
supabase = create_client(url, key)

# Busca contatos
resultado = (
    supabase
    .table("contatos")
    .select("*")
    .execute()
)

print("Contatos encontrados:")

# URL da Z-API
url_zapi = f"https://api.z-api.io/instances/{zapi_instance}/token/{zapi_token}/send-text"

# Cabeçalhos da requisição
headers = {
    "Client-Token": zapi_client_token,
    "Content-Type": "application/json"
}

# Percorre todos os contatos
for contato in resultado.data:

    nome = contato["nome"]
    telefone = contato["telefone"]

    mensagem = f"Olá, {nome}! Tudo bem com você?"

    payload = {
        "phone": telefone,
        "message": mensagem
    }

    response = requests.post(
        url_zapi,
        json=payload,
        headers=headers
    )

    print(f"Enviado para {nome}")
    print(f"Telefone: {telefone}")
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.text}")
    print("-" * 40)