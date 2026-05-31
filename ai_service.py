import os
import json
import time
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite")


def montar_url(modelo):
    return (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{modelo}:generateContent"
    )


def chamar_gemini(prompt, response_json=False):
    if not GEMINI_API_KEY:
        raise Exception("GEMINI_API_KEY não encontrada no .env")

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.1
        }
    }

    if response_json:
        payload["generationConfig"]["responseMimeType"] = "application/json"

    modelos_para_tentar = [
        GEMINI_MODEL,
        "gemini-2.5-flash-lite",
        "gemini-2.5-flash"
    ]

    ultimo_erro = None

    for modelo in modelos_para_tentar:
        try:
            response = requests.post(
                montar_url(modelo),
                params={"key": GEMINI_API_KEY},
                json=payload,
                timeout=45
            )

            if response.status_code == 503:
                ultimo_erro = "503 Service Unavailable"
                print(f"Modelo {modelo} indisponível. Tentando outro...")
                time.sleep(2)
                continue

            response.raise_for_status()

            data = response.json()
            return data["candidates"][0]["content"]["parts"][0]["text"]

        except Exception as erro:
            ultimo_erro = erro
            print(f"Erro ao chamar modelo {modelo}: {erro}")
            time.sleep(1)

    raise Exception(f"Falha ao chamar Gemini. Último erro: {ultimo_erro}")


def interpretar_mensagem(texto_usuario):
    data_atual = datetime.now().date().isoformat()

    prompt = f"""
Você é um assistente financeiro.

Hoje é {data_atual}.

Sua tarefa é interpretar mensagens curtas enviadas por usuários no Telegram.

A mensagem pode ser:
1. Registro de despesa.
2. Registro de receita.
3. Pedido de resumo financeiro.
4. Mensagem desconhecida.

Responda SOMENTE em JSON válido.
Não escreva texto fora do JSON.

Formato obrigatório:

{{
  "intencao": "registrar",
  "tipo": "despesa",
  "valor": 0,
  "categoria": "outros",
  "descricao": "descrição curta",
  "periodo": "geral",
  "data": "{data_atual}"
}}

Valores aceitos para intencao:
- registrar
- resumo
- desconhecida

Valores aceitos para tipo:
- despesa
- receita
- nenhum

Categorias aceitas:
- alimentação
- transporte
- mercado
- moradia
- saúde
- educação
- lazer
- salário
- freela
- pix
- venda
- outros

Valores aceitos para periodo:
- geral
- semana
- semana_passada
- mes
- mes_passado

Regras de data:
- Sempre retorne uma data real no formato AAAA-MM-DD.
- Se o usuário não mencionar data, use hoje: {data_atual}.
- Se disser "hoje", use {data_atual}.
- Se disser "ontem", use o dia anterior.
- Se disser "semana passada", use uma data aproximadamente 7 dias antes.
- Se disser "mês passado" ou "mes passado", use uma data do mês anterior.

Regras para resumo:
- "resumo", "saldo" ou "relatório" sem período claro: periodo "geral".
- "resumo da semana", "essa semana" ou "últimos 7 dias": periodo "semana".
- "resumo da semana passada": periodo "semana_passada".
- "resumo do mês", "resumo mensal", "este mês" ou "mês atual": periodo "mes".
- "resumo do mês passado" ou "resumo mes passado": periodo "mes_passado".

Regras para despesas:
- Mesmo sem a palavra "gastei", entenda como despesa frases como:
  - almocei e deu 38 reais
  - lanchei por 15
  - paguei o uber 22
  - comprei pão por 12
  - mercado deu 90
  - tomei café e deu 10

Regras para receitas:
- Entenda como receita frases como:
  - caiu 1200
  - entrou 500
  - recebi 300
  - salário de 1200
  - ganhei 200
  - pix recebido de 100

Categorias:
- comida, almoço, lanche, restaurante, café, delivery, iFood: alimentação.
- uber, ônibus, gasolina, transporte, metrô: transporte.
- mercado, supermercado, compras para casa: mercado.
- aluguel, condomínio, luz, água, internet: moradia.
- remédio, farmácia, consulta, médico: saúde.
- curso, faculdade, livro, material escolar: educação.
- cinema, show, jogo, passeio: lazer.
- salário: salário.
- freela ou freelance: freela.
- pix recebido: pix.
- venda ou vendi: venda.
- se não houver categoria clara: outros.

Exemplos:

Mensagem: "gastei 30 reais no mercado"
Resposta:
{{
  "intencao": "registrar",
  "tipo": "despesa",
  "valor": 30,
  "categoria": "mercado",
  "descricao": "compra no mercado",
  "periodo": "geral",
  "data": "{data_atual}"
}}

Mensagem: "ontem almocei e deu 38 reais"
Resposta:
{{
  "intencao": "registrar",
  "tipo": "despesa",
  "valor": 38,
  "categoria": "alimentação",
  "descricao": "almoço",
  "periodo": "geral",
  "data": "data de ontem em formato AAAA-MM-DD"
}}

Mensagem: "recebi 1000 mês passado"
Resposta:
{{
  "intencao": "registrar",
  "tipo": "receita",
  "valor": 1000,
  "categoria": "outros",
  "descricao": "receita recebida no mês passado",
  "periodo": "geral",
  "data": "uma data do mês passado em formato AAAA-MM-DD"
}}

Mensagem: "resumo mensal"
Resposta:
{{
  "intencao": "resumo",
  "tipo": "nenhum",
  "valor": 0,
  "categoria": "outros",
  "descricao": "resumo financeiro do mês atual",
  "periodo": "mes",
  "data": "{data_atual}"
}}

Mensagem: "resumo do mês passado"
Resposta:
{{
  "intencao": "resumo",
  "tipo": "nenhum",
  "valor": 0,
  "categoria": "outros",
  "descricao": "resumo financeiro do mês passado",
  "periodo": "mes_passado",
  "data": "{data_atual}"
}}

Mensagem do usuário:
"{texto_usuario}"
"""

    try:
        texto_resposta = chamar_gemini(prompt, response_json=True)
        resultado = json.loads(texto_resposta)

        print("Resposta da IA:", resultado)

        return {
            "intencao": resultado.get("intencao", "desconhecida"),
            "tipo": resultado.get("tipo", "nenhum"),
            "valor": resultado.get("valor", 0),
            "categoria": resultado.get("categoria", "outros"),
            "descricao": resultado.get("descricao", texto_usuario),
            "periodo": resultado.get("periodo", "geral"),
            "data": resultado.get("data", data_atual)
        }

    except Exception as erro:
        print("Erro na interpretação da IA:", erro)

        return {
            "intencao": "desconhecida",
            "tipo": "nenhum",
            "valor": 0,
            "categoria": "outros",
            "descricao": texto_usuario,
            "periodo": "geral",
            "data": data_atual
        }


def gerar_analise_financeira(resumo):
    prompt = f"""
Você é um assistente de educação financeira.

Gere uma análise curta, simples e educativa com base no resumo financeiro abaixo.

Regras:
- Não recomende investimentos.
- Não dê conselhos financeiros complexos.
- Foque em organização, consciência de gastos e planejamento.
- Use linguagem acessível.
- No máximo 5 linhas.

Resumo financeiro:
{resumo}
"""

    try:
        return chamar_gemini(prompt, response_json=False)

    except Exception as erro:
        print("Erro ao gerar análise financeira:", erro)
        return "Não consegui gerar uma análise detalhada agora, mas o resumo financeiro foi calculado normalmente."