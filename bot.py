import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler
from config import BOT_TOKEN, STATES, MESSAGES

# Configuração de logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Dicionário para armazenar dados dos usuários
user_data = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
    """Comando /start - Inicia a conversa"""
    user_id = update.effective_user.id
    user_data[user_id] = {
        'name': '',
        'age': '',
        'city': '',
        'hobby': ''
    }
    
    await update.message.reply_text(MESSAGES['welcome'])
    await update.message.reply_text(MESSAGES['ask_name'])
    
    return STATES['ASKING_NAME']

async def handle_name(update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
    """Processa a resposta do nome"""
    user_id = update.effective_user.id
    user_data[user_id]['name'] = update.message.text
    
    await update.message.reply_text(MESSAGES['ask_age'])
    return STATES['ASKING_AGE']

async def handle_age(update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
    """Processa a resposta da idade"""
    user_id = update.effective_user.id
    user_data[user_id]['age'] = update.message.text
    
    await update.message.reply_text(MESSAGES['ask_city'])
    return STATES['ASKING_CITY']

async def handle_city(update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
    """Processa a resposta da cidade"""
    user_id = update.effective_user.id
    user_data[user_id]['city'] = update.message.text
    
    await update.message.reply_text(MESSAGES['ask_hobby'])
    return STATES['ASKING_HOBBY']

async def handle_hobby(update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
    """Processa a resposta do hobby e finaliza"""
    user_id = update.effective_user.id
    user_data[user_id]['hobby'] = update.message.text
    
    # Cria resumo das respostas
    summary = f"""
{MESSAGES['thanks']}

👤 **Nome:** {user_data[user_id]['name']}
🎂 **Idade:** {user_data[user_id]['age']} anos
🏙️ **Cidade:** {user_data[user_id]['city']}
🎯 **Hobby:** {user_data[user_id]['hobby']}

{MESSAGES['restart']}
"""
    
    await update.message.reply_text(summary, parse_mode='Markdown')
    return STATES['COMPLETED']

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
    """Comando /cancel - Cancela a conversa"""
    await update.message.reply_text("Conversa cancelada. Use /start para começar novamente.")
    return ConversationHandler.END

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /help - Mostra ajuda"""
    help_text = """
🤖 **Bot de Teste - Comandos Disponíveis:**

/start - Iniciar conversa e responder perguntas
/help - Mostrar esta mensagem de ajuda
/cancel - Cancelar conversa atual

**Como funciona:**
1. Envie /start para começar
2. Responda as perguntas sequencialmente
3. Receba um resumo das suas respostas
4. Use /start novamente para recomeçar
"""
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler para erros"""
    logger.error(f"Erro no bot: {context.error}")
    if update and update.message:
        await update.message.reply_text("Desculpe, ocorreu um erro. Tente novamente.")

def main():
    """Função principal do bot"""
    try:
        # Cria a aplicação
        application = Application.builder().token(BOT_TOKEN).build()
        
        # Cria o handler de conversa
        conv_handler = ConversationHandler(
            entry_points=[CommandHandler('start', start)],
            states={
                STATES['ASKING_NAME']: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_name)],
                STATES['ASKING_AGE']: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_age)],
                STATES['ASKING_CITY']: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_city)],
                STATES['ASKING_HOBBY']: [MessageHandler(filters.TEXT & ~filters.COMMAND, handle_hobby)],
                STATES['COMPLETED']: [CommandHandler('start', start)]
            },
            fallbacks=[CommandHandler('cancel', cancel)]
        )
        
        # Adiciona handlers
        application.add_handler(conv_handler)
        application.add_handler(CommandHandler('help', help_command))
        
        # Adiciona handler de erro
        application.add_error_handler(error_handler)
        
        # Inicia o bot
        logger.info("Bot iniciado!")
        application.run_polling(allowed_updates=Update.ALL_TYPES)
        
    except Exception as e:
        logger.error(f"Erro ao iniciar bot: {e}")
        print(f"Erro ao iniciar bot: {e}")

if __name__ == '__main__':
    main() 