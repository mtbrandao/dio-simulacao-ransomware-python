# Malware simulado em Python: estudo e defesa

Projeto educacional da atividade DIO **“Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger”**. Os exemplos mostram, em laboratório local, conceitos de ransomware e keylogger e medidas de defesa.

## Escopo do laboratório

Todos os dados são fictícios e os scripts têm limites explícitos:

- `simulacao_ransomware.py` criptografa e descriptografa o arquivo fictício em etapas separadas, com opções de linha de comando. A cópia original é preservada; a chave de demonstração fica em `laboratorio_demo/chave_demo.key` para permitir a restauração na segunda execução.
- `keylogger.py` captura as teclas pressionadas durante a execução e as envia ao servidor local em `127.0.0.1:8765`.
- `servidor_demo.py` recebe os eventos e grava cada tecla com data e hora em `laboratorio_demo/teclas_recebidas.jsonl`.

O teste documentado foi executado no laboratório local: o cliente conectou ao servidor e as teclas digitadas apareceram no terminal do servidor e no arquivo de registro. O cliente usa um listener de teclado real; execute somente em ambiente próprio e autorizado. O destino está fixo em loopback, portanto a comunicação fica neste computador.

## Requisitos

- Python 3.9 ou superior
- Dependência `cryptography` para a demonstração de ransomware
- Dependência `pynput` para executar `keylogger.py`

## Como executar

Na pasta do projeto, crie e ative um ambiente virtual e instale a dependência:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m pip install pynput
```

No Windows, ative com `.venv\\Scripts\\activate` e use `python` no lugar de `python3`.

Para reproduzir o teste cliente-servidor, abra dois terminais na pasta do projeto. No primeiro, inicie o servidor:

```bash
python3 servidor_demo.py
```

No segundo terminal, execute o cliente e digite uma sequência de teste sem dados pessoais:

```bash
python3 keylogger.py
```

As teclas são exibidas pelo servidor e registradas em `laboratorio_demo/teclas_recebidas.jsonl`. Encerre o cliente com `Ctrl+C` e depois encerre o servidor. O arquivo de registro desta execução está incluído no repositório como evidência do teste.

Para testar a simulação de ransomware, execute primeiro a criptografia:

```bash
python3 simulacao_ransomware.py --criptografar
```

Isso cria `laboratorio_demo/arquivo_ficticio.txt.fernet` e salva a chave em `laboratorio_demo/chave_demo.key`. Depois, em uma segunda execução, restaure uma cópia legível:

```bash
python3 simulacao_ransomware.py --descriptografar
```

A cópia restaurada será `laboratorio_demo/arquivo_ficticio_restaurado.txt`. A opção `--decriptografar` também é aceita como alias. Para ver as opções disponíveis:

```bash
python3 simulacao_ransomware.py --help
```

## O que observar

1. A criptografia transforma o conteúdo legível em dados que dependem de uma chave para serem recuperados.
2. A chave é salva em `laboratorio_demo/chave_demo.key` para ser usada na etapa de descriptografia. O script mantém o original e gera cópias criptografada e restaurada.
3. O teste confirma a captura de teclas e seu recebimento no servidor local. O listener permanece ativo até ser interrompido; use apenas com autorização e com dados de teste.
4. Contexto, autorização, escopo e comportamento ajudam a avaliar o risco de uma ferramenta.

## Medidas de prevenção e resposta

- Mantenha sistema, navegador e aplicativos atualizados e use proteção antimalware ativa.
- Faça backups regulares, protegidos contra alteração, e teste a restauração.
- Use contas sem privilégios administrativos e autenticação multifator.
- Desconfie de anexos, links e instaladores inesperados; confirme a origem por outro canal.
- Restrinja permissões e monitore programas iniciados automaticamente e conexões incomuns.
- Em caso de suspeita, desconecte o equipamento da rede, preserve evidências e acione o suporte de segurança.

## Limitações

Este é um exercício didático. O cliente captura entrada real enquanto está em execução, mas não implementa persistência, furtividade, propagação ou conexão externa. Não execute em dispositivos ou sessões de outras pessoas.

## Estrutura

```text
.
├── README.md
├── requirements.txt
├── servidor_demo.py
├── keylogger.py
├── simulacao_ransomware.py
└── evidencias/
```

As capturas fornecidas estão em `evidencias/`: o editor com o texto de teste, o terminal do servidor exibindo teclas recebidas e o terminal do cliente conectado. O arquivo `laboratorio_demo/teclas_recebidas.jsonl` contém o registro detalhado da execução local e também está incluído no Git.

## Referências

- [Python — documentação oficial](https://docs.python.org/3/)
- [Fernet — documentação oficial da biblioteca cryptography](https://cryptography.io/en/latest/fernet/)
- [DIO — atividade do curso](https://web.dio.me/lab/simulando-um-malware-de-captura-de-dados-simples-em-python-e-aprendendo-a-se-proteger/)
