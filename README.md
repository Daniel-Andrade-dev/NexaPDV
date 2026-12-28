# NexaPDV

O **NexaPDV** é um sistema de Ponto de Venda (PDV) desenvolvido para simular o funcionamento de um caixa de supermercado.

A API permite gerenciar produtos, categorias, caixas e vendas.

## Objetivos

- Cadastrar e gerenciar produtos e categorias.
- Abrir, movimentar e fechar caixas.
- Registrar vendas e seus respectivos produtos.
- Finalizar vendas com diferentes formas de pagamento, incluindo PIX.

**Observação:** Os pagamentos são simulados.

## Como iniciar a API

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd NexaPDV
```

### 2. Criar o ambiente virtual

```bash
python3 -m venv venv
```

### 3. Ativar o ambiente virtual

**Linux:**

```bash
source venv/bin/activate
```

**Windows (CMD):**

```cmd
venv\Scripts\activate
```

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

Com o ambiente virtual ativado:

```bash
pip install -r requirements.txt
```

### 5. Iniciar o servidor

```bash
python app.py
```

Após iniciar o servidor, a API estará disponível em:

```text
http://127.0.0.1:5000
```

## Testando a API

Para testar os endpoints, importe o arquivo `.json` disponibilizado no projeto para o seu cliente de API (Bruno, Insomnia ou Postman).

Configure a variável `urlBase`:

```text
{{urlBase}} = http://127.0.0.1:5000
```

**Observação:** O servidor precisa estar em execução para realizar as requisições.

## Tecnologias utilizadas

- Python
- Flask
- SQLite3

## Sobre o projeto

O projeto foi desenvolvido por curiosidade e com o objetivo de aprender, na prática, como funciona um sistema de PDV de supermercado, principalmente suas regras de negócio e a organização do back-end.
