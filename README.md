# 🤖 Bot do Telegram - Teste

Bot simples do Telegram que faz perguntas sequenciais para testar funcionalidades básicas.

## 🚀 Funcionalidades

- Comando `/start` para iniciar conversa
- Perguntas sequenciais: nome, idade, cidade e hobby
- Resumo das respostas no final
- Comando `/help` para mostrar ajuda
- Comando `/cancel` para cancelar conversa

## 📋 Pré-requisitos

- Python 3.8+
- Token do bot do Telegram
- VPS da Hostinger (ou qualquer servidor Linux)

## 🛠️ Instalação Local (Desenvolvimento)

1. **Clone o repositório:**
```bash
git clone <seu-repositorio>
cd teste-bot
```

2. **Crie um ambiente virtual:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

3. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

4. **Configure o token:**
```bash
cp env.example .env
# Edite o arquivo .env e coloque seu token
```

5. **Execute o bot:**
```bash
python bot.py
```

## 🚀 Deploy na VPS da Hostinger

### Opção 1: Deploy Manual via Terminal

1. **Conecte-se à VPS via SSH:**
```bash
ssh usuario@seu-ip-vps
```

2. **Atualize o sistema:**
```bash
sudo apt update && sudo apt upgrade -y
```

3. **Instale dependências:**
```bash
sudo apt install python3 python3-pip python3-venv git nginx -y
```

4. **Clone o repositório:**
```bash
git clone <seu-repositorio>
cd teste-bot
```

5. **Configure o ambiente:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

6. **Configure o token:**
```bash
cp env.example .env
nano .env  # Edite e salve o token
```

7. **Teste o bot:**
```bash
python3 bot.py
```

8. **Configure o systemd para auto-start:**
```bash
sudo nano /etc/systemd/system/telegram-bot.service
```

Conteúdo do arquivo:
```ini
[Unit]
Description=Telegram Bot
After=network.target

[Service]
Type=simple
User=seu-usuario
WorkingDirectory=/home/seu-usuario/teste-bot
Environment=PATH=/home/seu-usuario/teste-bot/venv/bin
ExecStart=/home/seu-usuario/teste-bot/venv/bin/python bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

9. **Ative o serviço:**
```bash
sudo systemctl daemon-reload
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot
sudo systemctl status telegram-bot
```

### Opção 2: Deploy via Docker (Recomendado)

1. **Instale Docker na VPS:**
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
# Faça logout e login novamente
```

2. **Clone e configure:**
```bash
git clone <seu-repositorio>
cd teste-bot
cp env.example .env
nano .env  # Configure o token
```

3. **Execute com Docker Compose:**
```bash
docker-compose up -d
```

4. **Verifique os logs:**
```bash
docker-compose logs -f
```

### Opção 3: Deploy via CyberPanel

1. **Acesse o CyberPanel da sua VPS**
2. **Crie um novo site/aplicação Python**
3. **Configure o repositório Git**
4. **Configure as variáveis de ambiente**
5. **Deploy automático**

## 🔄 Deploy Automático via GitHub

1. **Configure GitHub Actions** (crie `.github/workflows/deploy.yml`):
```yaml
name: Deploy to VPS

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Deploy to VPS
      uses: appleboy/ssh-action@v0.1.5
      with:
        host: ${{ secrets.HOST }}
        username: ${{ secrets.USERNAME }}
        key: ${{ secrets.KEY }}
        script: |
          cd teste-bot
          git pull origin main
          docker-compose down
          docker-compose up -d --build
```

2. **Configure secrets no GitHub:**
   - `HOST`: IP da sua VPS
   - `USERNAME`: usuário da VPS
   - `KEY`: chave SSH privada

## 📁 Estrutura do Projeto

```
teste-bot/
├── bot.py              # Código principal do bot
├── config.py           # Configurações e constantes
├── requirements.txt    # Dependências Python
├── Dockerfile         # Container Docker
├── docker-compose.yml # Orquestração Docker
├── .env               # Variáveis de ambiente (não commitado)
├── env.example        # Exemplo de variáveis
├── .gitignore         # Arquivos ignorados pelo Git
└── README.md          # Este arquivo
```

## 🧪 Testando o Bot

1. **Envie `/start` para o bot**
2. **Responda as perguntas sequencialmente:**
   - Nome
   - Idade
   - Cidade
   - Hobby
3. **Receba o resumo das respostas**
4. **Use `/start` para recomeçar**

## 🔧 Comandos Úteis

- `/start` - Iniciar conversa
- `/help` - Mostrar ajuda
- `/cancel` - Cancelar conversa atual

## 📝 Logs

Os logs são salvos em:
- **Local:** Console
- **Docker:** `docker-compose logs -f`
- **Systemd:** `sudo journalctl -u telegram-bot -f`

## 🚨 Solução de Problemas

### Bot não responde
- Verifique se o token está correto
- Confirme se o bot está rodando
- Verifique os logs

### Erro de permissão
- Verifique se o usuário tem permissões adequadas
- Use `sudo` quando necessário

### Problemas de rede
- Verifique se a VPS tem acesso à internet
- Confirme se as portas necessárias estão abertas

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique os logs
2. Consulte a documentação do python-telegram-bot
3. Abra uma issue no GitHub

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT. 