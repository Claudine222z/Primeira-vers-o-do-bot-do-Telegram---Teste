@echo off
echo 🤖 Instalando Bot do Telegram...

echo 📦 Criando ambiente virtual...
python -m venv venv

echo 🔧 Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo 📥 Instalando dependências...
pip install --upgrade pip
pip install -r requirements.txt

echo 🔑 Configurando token...
if not exist .env (
    copy env.example .env
    echo ⚠️  IMPORTANTE: Edite o arquivo .env e coloque seu token do bot!
    echo 📝 Abra o arquivo .env em um editor de texto
    pause
)

echo ✅ Instalação concluída!
echo 🚀 Para executar o bot: python bot.py
pause 