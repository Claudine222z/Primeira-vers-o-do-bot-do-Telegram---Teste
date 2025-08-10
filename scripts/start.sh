#!/bin/bash

# Script de inicialização do bot do Telegram
# Uso: ./start.sh

echo "🤖 Iniciando Bot do Telegram..."

# Verifica se o arquivo .env existe
if [ ! -f .env ]; then
    echo "❌ Arquivo .env não encontrado!"
    echo "📝 Copie env.example para .env e configure o token"
    exit 1
fi

# Verifica se o Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 não está instalado!"
    exit 1
fi

# Cria ambiente virtual se não existir
if [ ! -d "venv" ]; then
    echo "🔧 Criando ambiente virtual..."
    python3 -m venv venv
fi

# Ativa ambiente virtual
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

# Instala/atualiza dependências
echo "📦 Instalando dependências..."
pip install -r requirements.txt

# Inicia o bot
echo "🚀 Iniciando bot..."
python bot.py 