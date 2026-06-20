# Integração Supabase + Z-API

Projeto desenvolvido em Python para ler contatos armazenados no Supabase e enviar mensagens automáticas via WhatsApp utilizando a Z-API.

## Tecnologias utilizadas

- Python
- Supabase
- Z-API
- Requests
- Dotenv

## Funcionalidades

- Conexão com Supabase
- Leitura da tabela de contatos
- Envio automático de mensagens para cada contato
- Configuração segura através de variáveis de ambiente

## Estrutura esperada da tabela

| id | nome | telefone |
|----|------|-----------|
| 1 | Lucas | 5592999999999 |

## Variáveis de ambiente

```env
SUPABASE_URL=
SUPABASE_KEY=

ZAPI_INSTANCE=
ZAPI_TOKEN=
ZAPI_CLIENT_TOKEN=
```

## Como executar

```bash
pip install -r requirements.txt
python main.py
```