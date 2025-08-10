FROM python:3.11-slim

# Define diretório de trabalho
WORKDIR /app

# Copia arquivos de dependências
COPY requirements.txt .

# Instala dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copia código do bot
COPY . .

# Cria usuário não-root para segurança
RUN useradd -m -u 1000 botuser && chown -R botuser:botuser /app
USER botuser

# Comando para executar o bot
CMD ["python", "bot.py"] 