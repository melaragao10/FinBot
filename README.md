# FinBot Social — Assistente Financeiro com IA via Telegram

## 1. Descrição do Projeto

O **FinBot Social** é um assistente financeiro com inteligência artificial integrado ao Telegram. O projeto foi desenvolvido como um MVP para a atividade **Projeto de IA com Impacto Social: Parte 2**.

A proposta do sistema é auxiliar pessoas que possuem dificuldades na organização e no controle da vida financeira. O usuário pode enviar mensagens simples pelo Telegram, como:

- gastei 30 reais no mercado
- ontem almocei e deu 38 reais
- recebi 1200 reais de salário
- recebi 1000 mês passado
- resumo mensal
- resumo do mês passado

A inteligência artificial interpreta a mensagem, identifica se é receita, despesa ou pedido de resumo, extrai o valor, classifica a categoria, identifica a data e salva os dados em um banco SQLite.

---

## 2. Impacto Social

O projeto possui impacto social por contribuir para a ampliação do acesso à educação financeira de maneira simples e intuitiva.

Muitas pessoas têm dificuldade para registrar gastos, controlar receitas e acompanhar seus hábitos de consumo. O FinBot Social busca reduzir essa barreira ao permitir que o controle financeiro seja feito por conversa no Telegram, sem necessidade de planilhas ou aplicativos complexos.

A ferramenta pode ajudar usuários a desenvolverem maior consciência sobre seus gastos, melhorarem a organização financeira e acompanharem melhor sua vida financeira cotidiana.

---

## 3. Funcionalidades do MVP

O MVP implementa as seguintes funcionalidades:

- Integração com bot do Telegram;
- Registro de despesas em linguagem natural;
- Registro de receitas em linguagem natural;
- Classificação automática por categoria;
- Interpretação de datas, como hoje, ontem e mês passado;
- Armazenamento das transações em banco SQLite;
- Resumo financeiro geral;
- Resumo financeiro da semana;
- Resumo financeiro do mês atual;
- Resumo financeiro do mês passado;
- Análise financeira simples gerada com IA;
- Comando para limpar dados de teste.

---

## 4. Arquitetura da Solução

Fluxo geral da aplicação:

Usuário no Telegram  
↓  
Bot do Telegram  
↓  
Backend Python  
↓  
Gemini API  
↓  
JSON estruturado  
↓  
Banco SQLite  
↓  
Resumo financeiro  
↓  
Resposta no Telegram  

A IA atua na etapa de interpretação da mensagem. Ela recebe o texto enviado pelo usuário e transforma a mensagem em uma estrutura organizada, contendo intenção, tipo, valor, categoria, descrição, período e data.

Exemplo de saída estruturada da IA:

{
  "intencao": "registrar",
  "tipo": "despesa",
  "valor": 38,
  "categoria": "alimentação",
  "descricao": "almoço",
  "periodo": "geral",
  "data": "2026-05-30"
}

---

## 5. Ferramentas Utilizadas

| Ferramenta | Função no projeto |
|---|---|
| Python | Backend da aplicação |
| Telegram Bot API | Interface de interação com o usuário |
| Gemini API | Camada de inteligência artificial |
| SQLite | Banco de dados local |
| python-telegram-bot | Biblioteca para integração com Telegram |
| python-dotenv | Leitura de variáveis de ambiente |
| requests | Consumo da API Gemini |

---

## 6. Justificativa Tecnológica

### Telegram

O Telegram foi escolhido por ser uma interface simples, gratuita e acessível. O usuário não precisa instalar um aplicativo novo nem aprender uma interface complexa.

### Python

Python foi utilizado por ser uma linguagem simples, produtiva e adequada para prototipagem de sistemas com inteligência artificial.

### SQLite

O SQLite foi escolhido por ser leve, local e suficiente para o escopo do MVP. Ele permite armazenar receitas, despesas, categorias, descrições e datas sem necessidade de configurar um servidor de banco de dados.

### Gemini API

A API Gemini foi utilizada para interpretar mensagens em linguagem natural. A escolha facilita a implementação do MVP, pois dispensa a necessidade de hospedar um modelo local pesado em nuvem.

Inicialmente, também foi considerada a possibilidade de usar um LLM local via Ollama, como Llama 3, por questões de privacidade. No entanto, para permitir uma entrega mais simples e reprodutível, a versão final utiliza a Gemini API.

### Arquivo .env

As chaves sensíveis, como o token do Telegram e a chave da Gemini API, são armazenadas em um arquivo `.env`. Esse arquivo não deve ser enviado ao GitHub.

---

## 7. Técnicas de IA Aplicadas

O projeto utiliza **engenharia de prompts** com exemplos no próprio prompt, técnica conhecida como **few-shot prompting**.

A IA recebe instruções e exemplos para interpretar mensagens como:

paguei 22 no uber

E retornar uma estrutura como:

{
  "intencao": "registrar",
  "tipo": "despesa",
  "valor": 22,
  "categoria": "transporte",
  "descricao": "corrida de uber",
  "periodo": "geral",
  "data": "2026-05-31"
}

O projeto também utiliza **saída estruturada em JSON**, permitindo que o backend processe a resposta da IA de forma organizada.

O projeto **não utiliza RAG**, **não utiliza embeddings** e **não utiliza fine-tuning**, pois o objetivo do MVP é interpretar mensagens curtas e consultar dados armazenados em banco relacional.

---

## 8. Estrutura do Projeto

FinBot/
│
├── app.py
├── ai_service.py
├── database.py
├── finance_service.py
├── requirements.txt
├── .env.example
└── .gitignore

### Descrição dos arquivos

| Arquivo | Descrição |
|---|---|
| app.py | Arquivo principal do bot. Recebe mensagens e responde ao usuário. |
| ai_service.py | Integração com a API Gemini e interpretação das mensagens. |
| database.py | Criação e manipulação do banco SQLite. |
| finance_service.py | Geração dos resumos financeiros por período. |
| requirements.txt | Dependências necessárias para rodar o projeto. |
| .env.example | Exemplo das variáveis de ambiente necessárias. |
| .gitignore | Arquivos ignorados pelo Git. |

---

## 9. Configuração do Ambiente

### 1. Clonar o repositório

git clone LINK_DO_REPOSITORIO_AQUI

cd FinBot

### 2. Instalar as dependências

pip install -r requirements.txt

### 3. Criar o arquivo .env

Crie um arquivo chamado `.env` com o seguinte conteúdo:

TELEGRAM_BOT_TOKEN=seu_token_do_telegram  
GEMINI_API_KEY=sua_chave_da_gemini  
GEMINI_MODEL=gemini-2.5-flash-lite  

O arquivo `.env` não deve ser enviado para o GitHub, pois contém chaves privadas.

### 4. Executar o projeto

python3 app.py

Se tudo estiver correto, o terminal exibirá:

Bot rodando...

---

## 10. Como Usar

No Telegram, abra o bot e envie:

/start

Exemplos de despesas:

- gastei 30 reais no mercado
- ontem almocei e deu 38 reais
- paguei 22 no uber
- comprei um livro de 45 reais

Exemplos de receitas:

- recebi 1200 reais de salário
- caiu 300 reais de freela
- recebi 1000 mês passado

Exemplos de resumos:

- resumo
- resumo da semana
- resumo mensal
- resumo do mês passado

Comando extra:

/limpar

Esse comando apaga os dados de teste do usuário.

---

## 11. Principal Trecho de IA

A principal parte de IA está no arquivo `ai_service.py`, na função:

interpretar_mensagem(texto_usuario)

Essa função monta um prompt e envia a mensagem do usuário para a Gemini API. A IA retorna um JSON estruturado com intenção, tipo, valor, categoria, descrição, período e data.

Trecho principal:

texto_resposta = chamar_gemini(prompt, response_json=True)
resultado = json.loads(texto_resposta)

return {
    "intencao": resultado.get("intencao", "desconhecida"),
    "tipo": resultado.get("tipo", "nenhum"),
    "valor": resultado.get("valor", 0),
    "categoria": resultado.get("categoria", "outros"),
    "descricao": resultado.get("descricao", texto_usuario),
    "periodo": resultado.get("periodo", "geral"),
    "data": resultado.get("data", data_atual)
}

Essa é a parte em que a IA transforma linguagem natural em dados processáveis pelo sistema.

---

## 12. Demonstração Prática

A demonstração prática deve mostrar:

1. O bot rodando no terminal;
2. O Telegram recebendo e respondendo mensagens em tempo real;
3. Registros de receitas e despesas;
4. Resumos por período;
5. O arquivo `ai_service.py`, mostrando o trecho principal da IA.

Exemplo de roteiro:

1. Rodar `python3 app.py`;
2. Enviar: `gastei 30 reais no mercado`;
3. Enviar: `ontem almocei e deu 38 reais`;
4. Enviar: `recebi 1200 reais de salário`;
5. Enviar: `recebi 1000 mês passado`;
6. Enviar: `resumo mensal`;
7. Enviar: `resumo do mês passado`;
8. Mostrar o trecho `interpretar_mensagem` no código.

Link do vídeo no YouTube:

COLE_AQUI_O_LINK_DO_YOUTUBE

---

## 13. Resultados Obtidos

O MVP desenvolvido conseguiu executar o fluxo completo da aplicação:

Mensagem do usuário → IA → JSON estruturado → Banco de dados → Resumo → Telegram

Resultados alcançados:

- Bot funcional no Telegram;
- Integração com IA generativa;
- Interpretação de linguagem natural;
- Registro de receitas e despesas;
- Classificação automática por categoria;
- Registro de datas interpretadas pela IA;
- Resumos financeiros por período;
- Análise educativa gerada pela IA.

---

## 14. Limitações

O projeto ainda possui algumas limitações:

- Depende de conexão com a internet;
- Depende da disponibilidade da API Gemini;
- O banco SQLite é local;
- Não possui painel gráfico;
- Mensagens muito ambíguas podem ser interpretadas incorretamente;
- Ainda não há autenticação avançada além do `user_id` do Telegram.

---

## 15. Melhorias Futuras

Possíveis melhorias futuras:

- Hospedagem em nuvem;
- Migração do banco para PostgreSQL ou Supabase;
- Dashboard web com gráficos;
- Exportação de relatórios em PDF;
- Metas financeiras mensais;
- Alertas de excesso de gastos;
- Uso de modelo local via Ollama para maior privacidade;
- Integração com outros canais, como WhatsApp ou web app.

---

## 16. Autoria

Projeto desenvolvido por:

**Melissa Aragão Leite**  
**RGM:** 33999554

Entrega referente ao projeto **IA com Impacto Social: Parte 2**.

---

## 17. Licença

Este projeto foi desenvolvido para fins acadêmicos.
