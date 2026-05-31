import os
from datetime import datetime
from dotenv import load_dotenv

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

from database import init_db, salvar_transacao, apagar_transacoes
from ai_service import interpretar_mensagem
from finance_service import gerar_resumo_financeiro

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensagem = """
Olá! Eu sou o FinBot Social.

Sou um assistente financeiro com IA para ajudar você a organizar receitas e despesas pelo Telegram.

Você pode me enviar mensagens como:

Despesas:
- gastei 30 reais no mercado
- paguei 22 no uber
- ontem almocei e deu 38 reais
- comprei um livro de 45 reais

Receitas:
- recebi 1200 reais de salário
- caiu 300 reais de freela
- recebi 1000 mês passado

Resumos:
- resumo
- resumo da semana
- resumo mensal
- quanto gastei essa semana?

Comando extra:
- /limpar apaga seus dados de teste
"""
    await update.message.reply_text(mensagem)


async def ajuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensagem = """
Exemplos de uso:

Registrar despesa:
"gastei 50 reais no mercado"
"paguei 20 no ônibus"
"ontem almocei e deu 38 reais"

Registrar receita:
"recebi 1200 reais de salário"
"recebi 1000 mês passado"
"caiu 200 reais de freela"

Pedir resumo:
"resumo"
"resumo da semana"
"resumo mensal"

A IA interpreta sua mensagem, inclusive a data, e organiza as informações automaticamente.
"""
    await update.message.reply_text(mensagem)


async def limpar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    apagar_transacoes(user_id)
    await update.message.reply_text("Seus dados de teste foram apagados.")


def validar_data(data_texto):
    try:
        datetime.fromisoformat(data_texto)
        return data_texto
    except Exception:
        return datetime.now().date().isoformat()


async def responder_mensagem(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    texto_original = update.message.text

    await update.message.reply_text("Processando com IA...")

    resultado_ia = interpretar_mensagem(texto_original)

    intencao = resultado_ia.get("intencao", "desconhecida")
    tipo = resultado_ia.get("tipo", "nenhum")
    valor = resultado_ia.get("valor", 0)
    categoria = resultado_ia.get("categoria", "outros")
    descricao = resultado_ia.get("descricao", texto_original)
    periodo = resultado_ia.get("periodo", "geral")
    data = validar_data(resultado_ia.get("data", datetime.now().date().isoformat()))

    if intencao == "resumo":
        resposta = gerar_resumo_financeiro(user_id, periodo=periodo, usar_ia=True)
        await update.message.reply_text(resposta)
        return

    if intencao == "registrar":
        try:
            valor = float(valor)
        except ValueError:
            valor = 0

        if tipo not in ["receita", "despesa"] or valor <= 0:
            await update.message.reply_text(
                "Não consegui identificar corretamente essa movimentação. "
                "Tente escrever algo como: gastei 30 reais no mercado."
            )
            return

        salvar_transacao(
            user_id=user_id,
            tipo=tipo,
            valor=valor,
            categoria=categoria,
            descricao=descricao,
            data=data
        )

        if tipo == "receita":
            resposta = f"""
Receita registrada com IA:

Valor: R$ {valor:.2f}
Categoria: {categoria}
Descrição: {descricao}
Data: {data}
"""
        else:
            resposta = f"""
Despesa registrada com IA:

Valor: R$ {valor:.2f}
Categoria: {categoria}
Descrição: {descricao}
Data: {data}
"""

        await update.message.reply_text(resposta)
        return

    await update.message.reply_text(
        "Não entendi sua mensagem.\n\n"
        "Tente escrever algo como:\n"
        "- gastei 30 reais no mercado\n"
        "- recebi 1200 reais de salário\n"
        "- recebi 1000 mês passado\n"
        "- resumo da semana"
    )


def main():
    init_db()
    print("Bot rodando...")

    if not TOKEN:
        print("Erro: TELEGRAM_BOT_TOKEN não encontrado no arquivo .env")
        return

    app = (
        ApplicationBuilder()
        .token(TOKEN)
        .connect_timeout(30)
        .read_timeout(30)
        .write_timeout(30)
        .pool_timeout(30)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ajuda", ajuda))
    app.add_handler(CommandHandler("limpar", limpar))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder_mensagem))

    app.run_polling()


if __name__ == "__main__":
    main()