# Chat-Bot-YT | Dev IA

Chatbot de inteligência artificial desenvolvido em Python, utilizando o modelo Llama 3.2 através do Ollama. O projeto demonstra como criar um assistente local com personalidade personalizável e memória persistente em JSON, diretamente pelo terminal.

## Funcionalidades

- Conversa com o modelo Llama 3.2 executado localmente pelo Ollama.
- Personalidade definida por uma mensagem de sistema.
- Respostas em português, conforme a instrução de personalidade.
- Armazenamento do histórico de mensagens em `historico.json`.
- Recuperação do histórico ao reiniciar o programa.
- Execução sem necessidade de uma chave de API externa, com o Ollama local.

## Tecnologias utilizadas

- Python
- Ollama (biblioteca Python e serviço local)
- Llama 3.2
- JSON (biblioteca padrão do Python)

## Pré-requisitos

- Python 3 instalado (a biblioteca Ollama declara suporte a partir do Python 3.8; recomenda-se uma versão atual do Python).
- Git, caso deseje clonar o repositório.
- [Ollama](https://ollama.com/download) instalado e em execução.
- Espaço em disco e memória suficientes para executar o modelo local.

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/pedrogustavoo/Chat-Bot-YT.git
cd Chat-Bot-YT
```

### 2. Crie um ambiente virtual (recomendado)

```bash
python -m venv .venv
```

Ative o ambiente no Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

### 3. Instale as dependências

Se necessário, atualize o pip (opcional):

```bash
python -m pip install --upgrade pip
```

Instale as dependências do projeto:

```bash
python -m pip install -r requirements.txt
```

### 4. Baixe o modelo de inteligência artificial

Com o Ollama em execução, abra o terminal e execute:

```bash
ollama pull llama3.2
```

Se o serviço local não estiver em execução, abra o aplicativo Ollama ou execute `ollama serve` em outro terminal.

### 5. Execute o chatbot

A partir da pasta do projeto:

```bash
python chatbot.py
```

Digite sua mensagem quando aparecer `Você:`. Para encerrar o programa, digite `sair`. Mensagens vazias são ignoradas.

## Estrutura do projeto

```text
Chat-Bot-YT/
├── chatbot.py        # Comunicação com o modelo e loop de conversa
├── historico.py      # Leitura e gravação das mensagens
├── historico.json    # Gerado automaticamente durante a conversa
├── requirements.txt # Dependências externas do Python
├── LICENSE          # Licença do projeto
└── README.md         # Documentação do projeto
```

## Como funciona?

1. O módulo `historico.py` tenta carregar as mensagens anteriores do arquivo JSON. Se o arquivo não existir ou contiver JSON inválido, inicia com uma lista vazia.
2. O arquivo `chatbot.py` recebe a mensagem do usuário pelo terminal.
3. A função `chat()` envia a personalidade, o histórico completo e a mensagem atual ao modelo `llama3.2`.
4. A resposta é exibida no terminal.
5. As mensagens do usuário e do assistente são salvas no arquivo JSON.
6. O processo se repete até que o usuário digite `sair`.

## Personalizando o chatbot

Para alterar o nome, idioma ou comportamento do assistente, edite a variável `personalidade` no arquivo `chatbot.py`:

```python
personalidade = """
    - Só responda em Português.
    - Seu nome é Dev IA
"""
```

Para trocar de modelo, altere o parâmetro `model` da função `chat()` e baixe o modelo correspondente pelo Ollama.

## Memória e privacidade

O histórico é salvo em texto simples no arquivo `historico.json`, criado automaticamente após a primeira resposta. Para começar uma nova conversa sem memória anterior, encerre o chatbot e exclua esse arquivo antes de executar o programa novamente.

O histórico não deve ser publicado no GitHub. Para evitar o envio de conversas pessoais e arquivos desnecessários, crie um arquivo `.gitignore` na raiz do projeto com o seguinte conteúdo:

```gitignore
.venv/
__pycache__/
historico.json
*.pyc
```

## Limitações

- O histórico completo é reenviado a cada mensagem, sem controle do tamanho do contexto.
- O chatbot depende do serviço local do Ollama e do modelo instalado.
- A versão atual utiliza o terminal e não possui interface gráfica.
- Erros de conexão com o Ollama não são tratados pelo chatbot.

## Autor

Desenvolvido por [Pedro Gustavo](https://github.com/pedrogustavoo).
