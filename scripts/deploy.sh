#!/bin/bash

# Script de deploy para VPS
# Uso: ./deploy.sh

echo "🚀 Deploy do Bot do Telegram na VPS..."

# Verifica se está rodando como root
if [ "$EUID" -eq 0 ]; then
    echo "❌ Não execute como root!"
    exit 1
fi

# Atualiza sistema
echo "📦 Atualizando sistema..."
sudo apt update && sudo apt upgrade -y

# Instala dependências
echo "🔧 Instalando dependências..."
sudo apt install python3 python3-pip python3-venv git curl -y

# Instala Docker (opcional)
read -p "🐳 Deseja instalar Docker? (y/n): " install_docker
if [ "$install_docker" = "y" ]; then
    echo "🐳 Instalando Docker..."
    curl -fsSL https://get.docker.com -o get-docker.sh
    sudo sh get-docker.sh
    sudo usermod -aG docker $USER
    echo "✅ Docker instalado! Faça logout e login novamente."
fi

# Cria diretório do projeto
echo "📁 Configurando projeto..."
mkdir -p ~/teste-bot
cd ~/teste-bot

# Clona repositório (substitua pela URL do seu repo)
echo "📥 Clonando repositório..."
read -p "🔗 URL do repositório Git: " repo_url
git clone $repo_url .

# Configura ambiente
echo "🔧 Configurando ambiente..."
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configura token
echo "🔑 Configurando token..."
cp env.example .env
echo "📝 Edite o arquivo .env com seu token do bot"
nano .env

# Testa bot
echo "🧪 Testando bot..."
python3 bot.py &
BOT_PID=$!
sleep 5
kill $BOT_PID

echo "✅ Deploy concluído!"
echo "📝 Para iniciar o bot: cd ~/teste-bot && ./scripts/start.sh"
echo "🐳 Para usar Docker: docker-compose up -d" 