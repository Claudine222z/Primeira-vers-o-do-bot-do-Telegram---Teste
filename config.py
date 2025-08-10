import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

# Configurações do bot
BOT_TOKEN = os.getenv('BOT_TOKEN', '8339769852:AAGlEc_q042hIs3nLOlG9uroUiMn-EkKwQ0')

# Estados da conversa
STATES = {
    'INIT': 'INIT',
    'ASKING_NAME': 'ASKING_NAME',
    'ASKING_AGE': 'ASKING_AGE',
    'ASKING_CITY': 'ASKING_CITY',
    'ASKING_HOBBY': 'ASKING_HOBBY',
    'COMPLETED': 'COMPLETED'
}

# Mensagens do bot
MESSAGES = {
    'welcome': 'Olá! Bem-vindo ao bot de teste! Vou fazer algumas perguntas para conhecê-lo melhor.',
    'ask_name': 'Qual é o seu nome?',
    'ask_age': 'Quantos anos você tem?',
    'ask_city': 'Em qual cidade você mora?',
    'ask_hobby': 'Qual é o seu hobby favorito?',
    'thanks': 'Obrigado pelas respostas! Aqui está um resumo do que você me disse:',
    'restart': 'Para começar novamente, envie /start'
} 