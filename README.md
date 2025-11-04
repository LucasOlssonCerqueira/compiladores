# Mini-Compilador: Calculadora de Expressões Aritméticas

Este programa demonstra os conceitos fundamentais de um compilador, implementando uma calculadora que processa expressões aritméticas simples. O projeto foi desenvolvido como parte de um trabalho acadêmico sobre compiladores.

## 📋 Descrição

O programa lê uma string contendo uma expressão aritmética (ex: `"10 + 2 * 3"`) e calcula o resultado, exibindo os valores tanto em decimal quanto em hexadecimal. A implementação segue a arquitetura de um compilador tradicional, dividida em duas fases principais:

1. **Análise Léxica (Lexer)**: Converte o texto de entrada em tokens
2. **Análise Sintática e Interpretação (Interpreter)**: Processa os tokens e calcula o resultado

## 🏗️ Arquitetura do Projeto

### Classe `Lexer` (Analisador Léxico)

Responsável por ler a string de entrada e converter em tokens. Tokens são unidades significativas do código fonte (números, operadores, etc.).

#### Métodos Principais:

- **`__init__(self, text)`**: Inicializa o Lexer com o texto de entrada
  - `text`: String contendo a expressão aritmética (ex: "10 + 2 * 3")
  - Inicializa a posição atual na string e o caractere corrente

- **`skip_whitespace()`**: Pula espaços em branco na entrada
  - Este método é chamado para ignorar espaços, tabs, etc.

- **`advance()`**: Move o ponteiro para o próximo caractere na string
  - Atualiza `current_char` ou define como `None` se chegou ao fim

- **`integer()`**: Lê um número inteiro (sequência de dígitos)
  - Retorna uma string contendo o número (ex: "123")

- **`get_next_token()`**: Método principal do Lexer que identifica o tipo de cada token
  - Retorna um objeto `Token` contendo o tipo e o valor
  - Tipos de tokens suportados:
    - `INTEGER`: Números inteiros
    - `PLUS`: Operador de adição (+)
    - `MINUS`: Operador de subtração (-)
    - `MUL`: Operador de multiplicação (*)
    - `DIV`: Operador de divisão (/)
    - `EOF`: Fim da entrada

### Classe `Interpreter` (Parser com Avaliação)

Responsável por processar os tokens e calcular o resultado da expressão. Usa a técnica de **descida recursiva** para respeitar a precedência de operadores.

#### Hierarquia de Precedência:

A precedência é garantida através da estrutura recursiva dos métodos:

1. **`factor()`** - Maior precedência
   - Processa fatores (números inteiros)
   - Fator é a unidade básica de uma expressão (número)
   - Exemplo: `factor()` retorna `10` para o token `INTEGER 10`

2. **`term()`** - Precedência média
   - Processa termos (multiplicação e divisão)
   - Termos têm precedência sobre expressões (adição/subtração)
   - Este método garante que `*` e `/` sejam calculados antes de `+` e `-`
   - Exemplo: `"2 * 3"` → `term()` retorna `6`
   - Exemplo: `"10 / 2"` → `term()` retorna `5.0`

3. **`expr()`** - Menor precedência
   - Processa expressões (adição e subtração)
   - Este é o ponto de entrada principal do parser
   - Expressões têm menor precedência, então são processadas por último
   - Exemplo: `"10 + 2 * 3"` → `expr()` retorna `16`
     - (porque `2 * 3` é calculado primeiro no `term()`, depois `10 + 6`)

#### Métodos Principais:

- **`__init__(self, lexer)`**: Inicializa o Interpreter com um Lexer
  - Cria uma lista `numeros_encontrados` para armazenar os números encontrados

- **`eat(token_type)`**: Consome um token do tipo esperado
  - Se o token atual não for do tipo esperado, lança uma exceção
  - Se for correto, avança para o próximo token
  - `token_type`: Tipo do token esperado (ex: 'INTEGER', 'PLUS')

- **`factor()`**: Processa números inteiros
  - Retorna o valor do número inteiro
  - Armazena o número encontrado em `numeros_encontrados` para exibição posterior

- **`term()`**: Processa multiplicações e divisões
  - Retorna o resultado das multiplicações e divisões (int ou float)
  - Verifica divisão por zero e lança exceção se necessário

- **`expr()`**: Processa adições e subtrações
  - Retorna o resultado final da expressão (int ou float)
  - Este é o método chamado para calcular o resultado

### Função `main()`

Função principal do programa que interage com o usuário:
- Solicita entrada do usuário através de `input()`
- Cria uma instância do `Lexer` com o texto digitado
- Cria uma instância do `Interpreter` com o lexer
- Chama `interpreter.expr()` e exibe o resultado
- Mostra todos os valores encontrados e o resultado em decimal e hexadecimal
- Permite sair do programa digitando `'sair'`

## 🚀 Como Usar

### Requisitos

- Python 3.6 ou superior

### Execução

```bash
python calculadora.py
```

### Exemplos de Uso

Ao executar o programa, você pode digitar expressões aritméticas:

```
Digite uma expressão (ou 'sair' para encerrar): 10 + 2 * 3
```

A saída será:

```
------------------------------------------------------------
Valores encontrados na expressão:
------------------------------------------------------------
  Valor 1:         10 (decimal) →      0XA (hexadecimal)
  Valor 2:          2 (decimal) →      0X2 (hexadecimal)
  Valor 3:          3 (decimal) →      0X3 (hexadecimal)
------------------------------------------------------------
Resultado:         16 (decimal) →     0X10 (hexadecimal)
------------------------------------------------------------
```

### Operações Suportadas

- **Adição**: `+`
- **Subtração**: `-`
- **Multiplicação**: `*`
- **Divisão**: `/`

### Exemplos de Expressões

- `10 + 2 * 3` → Resultado: `16`
- `20 - 5 / 2` → Resultado: `17.5`
- `3 * 4 + 1` → Resultado: `13`
- `100 / 4 - 10` → Resultado: `15.0`

### Encerrar o Programa

Digite `'sair'` para encerrar o programa.

## 🔍 Como Funciona a Precedência de Operadores

A técnica de **descida recursiva** garante que a precedência de operadores seja respeitada:

1. **`factor()`** é chamado primeiro e processa números
2. **`term()`** chama `factor()` e processa `*` e `/` (maior precedência)
3. **`expr()`** chama `term()` e processa `+` e `-` (menor precedência)

**Exemplo de execução para `"10 + 2 * 3"`:**

```
expr() chama term() para "10"
  term() chama factor() → retorna 10
  term() retorna 10

expr() vê "+", chama term() para "2 * 3"
  term() chama factor() → retorna 2
  term() vê "*", chama factor() → retorna 3
  term() calcula 2 * 3 = 6 e retorna 6

expr() calcula 10 + 6 = 16 e retorna 16
```

## 📊 Exibição em Hexadecimal

O programa exibe todos os valores em dois formatos:
- **Decimal**: Formato numérico padrão
- **Hexadecimal**: Representação em base 16 (ex: `0XA`, `0X10`)

Valores fracionários (resultado de divisões) que não podem ser convertidos para inteiros são exibidos apenas em decimal.

## 🎯 Conceitos de Compiladores Demonstrados

Este projeto demonstra os seguintes conceitos fundamentais de compiladores:

1. **Análise Léxica**: Conversão de texto em tokens
2. **Análise Sintática**: Processamento de tokens seguindo regras gramaticais
3. **Precedência de Operadores**: Respeito à ordem de precedência através de parsing recursivo
4. **Avaliação de Expressões**: Cálculo direto sem construção de AST (Abstract Syntax Tree)

## 📝 Estrutura do Código

O código está organizado em um único arquivo `calculadora.py` contendo:

- Definição do tipo `Token` (usando `namedtuple`)
- Classe `Lexer` com métodos de análise léxica
- Classe `Interpreter` com métodos de parsing e avaliação
- Função `main()` para interação com o usuário

## 🐛 Tratamento de Erros

O programa trata os seguintes erros:

- **Caracteres inválidos**: Lança exceção se encontrar caractere não reconhecido
- **Tokens inesperados**: Lança exceção se a estrutura da expressão estiver incorreta
- **Divisão por zero**: Lança exceção se tentar dividir por zero
- **Interrupção pelo usuário**: Trata `KeyboardInterrupt` (Ctrl+C) graciosamente

## 👨‍💻 Autor

Projeto de Compiladores - Faculdade

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais.

