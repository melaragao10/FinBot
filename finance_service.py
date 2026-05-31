from datetime import datetime, timedelta

from database import buscar_transacoes
from ai_service import gerar_analise_financeira


def filtrar_por_periodo(transacoes, periodo):
    hoje = datetime.now().date()

    if periodo == "semana":
        inicio = hoje - timedelta(days=7)
        fim = hoje

    elif periodo == "semana_passada":
        fim = hoje - timedelta(days=7)
        inicio = fim - timedelta(days=7)

    elif periodo == "mes":
        inicio = hoje.replace(day=1)
        fim = hoje

    elif periodo == "mes_passado":
        primeiro_dia_mes_atual = hoje.replace(day=1)
        ultimo_dia_mes_passado = primeiro_dia_mes_atual - timedelta(days=1)
        inicio = ultimo_dia_mes_passado.replace(day=1)
        fim = ultimo_dia_mes_passado

    else:
        return transacoes

    transacoes_filtradas = []

    for transacao in transacoes:
        tipo, valor, categoria, descricao, data = transacao

        try:
            data_transacao = datetime.fromisoformat(data).date()
        except Exception:
            continue

        if inicio <= data_transacao <= fim:
            transacoes_filtradas.append(transacao)

    return transacoes_filtradas


def nome_periodo(periodo):
    if periodo == "semana":
        return "da semana"
    elif periodo == "semana_passada":
        return "da semana passada"
    elif periodo == "mes":
        return "do mês"
    elif periodo == "mes_passado":
        return "do mês passado"
    else:
        return "geral"


def montar_resumo(user_id, periodo="geral"):
    transacoes = buscar_transacoes(user_id)
    transacoes = filtrar_por_periodo(transacoes, periodo)

    total_receitas = 0
    total_despesas = 0
    categorias_despesas = {}
    categorias_receitas = {}

    for tipo, valor, categoria, descricao, data in transacoes:
        if tipo == "despesa":
            total_despesas += valor
            categorias_despesas[categoria] = categorias_despesas.get(categoria, 0) + valor

        elif tipo == "receita":
            total_receitas += valor
            categorias_receitas[categoria] = categorias_receitas.get(categoria, 0) + valor

    saldo = total_receitas - total_despesas

    return {
        "periodo": periodo,
        "total_receitas": round(total_receitas, 2),
        "total_despesas": round(total_despesas, 2),
        "saldo": round(saldo, 2),
        "categorias_receitas": categorias_receitas,
        "categorias_despesas": categorias_despesas,
        "quantidade_transacoes": len(transacoes)
    }


def formatar_categorias(categorias):
    if not categorias:
        return "Nenhum registro.\n"

    texto = ""

    for categoria, valor in categorias.items():
        texto += f"- {categoria}: R$ {valor:.2f}\n"

    return texto


def gerar_resumo_financeiro(user_id, periodo="geral", usar_ia=True):
    resumo = montar_resumo(user_id, periodo)

    if resumo["quantidade_transacoes"] == 0:
        return f"Você ainda não possui movimentações registradas para o período {nome_periodo(periodo)}."

    texto_receitas = formatar_categorias(resumo["categorias_receitas"])
    texto_despesas = formatar_categorias(resumo["categorias_despesas"])

    resposta = f"""
Resumo financeiro {nome_periodo(periodo)}:

Total de receitas: R$ {resumo['total_receitas']:.2f}
Total de despesas: R$ {resumo['total_despesas']:.2f}
Saldo atual: R$ {resumo['saldo']:.2f}

Receitas por categoria:
{texto_receitas}
Despesas por categoria:
{texto_despesas}
"""

    if usar_ia:
        analise = gerar_analise_financeira(resumo)
        resposta += f"\nAnálise da IA:\n{analise}"

    return resposta