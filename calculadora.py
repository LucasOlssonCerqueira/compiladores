from collections import namedtuple

# Define o tipo Token como uma namedtuple para representar os tokens
# Cada token tem um tipo (INTEGER, PLUS, MINUS, MUL, DIV, EOF) e um valor
Token = namedtuple('Token', ['type', 'value'])


class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0  # Posição atual na string
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None
    
    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace():
            self.advance()
    
    def advance(self):
        self.pos += 1
        if self.pos >= len(self.text):
            self.current_char = None
        else:
            self.current_char = self.text[self.pos]
    
    def integer(self):

        result = ''
        while self.current_char is not None and self.current_char.isdigit():
            result += self.current_char
            self.advance()
        return result
    
    def get_next_token(self):
        while self.current_char is not None:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue
            
            if self.current_char.isdigit():
                return Token('INTEGER', int(self.integer()))
            
            if self.current_char == '+':
                self.advance()
                return Token('PLUS', '+')
            
            if self.current_char == '-':
                self.advance()
                return Token('MINUS', '-')
            
            if self.current_char == '*':
                self.advance()
                return Token('MUL', '*')
            
            if self.current_char == '/':
                self.advance()
                return Token('DIV', '/')
            
            raise Exception(f'Caractere inválido: {self.current_char}')
        
        return Token('EOF', None)


class Interpreter:
    def __init__(self, lexer):
        self.lexer = lexer
        self.current_token = self.lexer.get_next_token()
        self.numeros_encontrados = []
    
    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            raise Exception(f'Token inesperado: esperado {token_type}, encontrado {self.current_token.type}')
    
    def factor(self):
        token = self.current_token
        self.eat('INTEGER')
        self.numeros_encontrados.append(token.value)
        return token.value
    
    def term(self):
        result = self.factor()
        
        while self.current_token.type in ('MUL', 'DIV'):
            token = self.current_token
            if token.type == 'MUL':
                self.eat('MUL')
                result = result * self.factor()
            elif token.type == 'DIV':
                self.eat('DIV')
                divisor = self.factor()
                if divisor == 0:
                    raise Exception('Divisão por zero!')
                result = result / divisor
        
        return result
    
    def expr(self):
        result = self.term()
        
        while self.current_token.type in ('PLUS', 'MINUS'):
            token = self.current_token
            if token.type == 'PLUS':
                self.eat('PLUS')
                result = result + self.term()
            elif token.type == 'MINUS':
                self.eat('MINUS')
                result = result - self.term()
        
        return result


def main():
    print("=" * 60)
    print("Calculadora de Expressões Aritméticas")
    print("Mini-Compilador - Demonstração de Lexer e Parser")
    print("=" * 60)
    print("\nOperações suportadas: +, -, *, /")
    print("Exemplo: 10 + 2 * 3")
    print("Digite 'sair' para encerrar o programa\n")
    
    while True:
        try:
            text = input("Digite uma expressão (ou 'sair' para encerrar): ").strip()
            
            if text.lower() == 'sair':
                print("\n" + "=" * 60)
                print("Programa encerrado. Até logo!")
                print("=" * 60)
                break
            
            if not text:
                print("Por favor, digite uma expressão válida.\n")
                continue
            
            lexer = Lexer(text)
            interpreter = Interpreter(lexer)
            resultado = interpreter.expr()
            
            print("\n" + "-" * 60)
            print("Valores encontrados na expressão:")
            print("-" * 60)
            
            for i, num in enumerate(interpreter.numeros_encontrados, 1):
                hex_valor = hex(num).upper()
                print(f"  Valor {i}: {num:>10} (decimal) → {hex_valor:>8} (hexadecimal)")
            
            print("-" * 60)
            
            if isinstance(resultado, float):
                resultado_int = int(resultado)
                if resultado_int == resultado:
                    hex_resultado = hex(resultado_int).upper()
                    print(f"Resultado: {resultado:>10} (decimal) → {hex_resultado:>8} (hexadecimal)")
                else:
                    print(f"Resultado: {resultado:>10} (decimal)")
                    print(f"          (valor fracionário não pode ser convertido para hexadecimal)")
            else:
                hex_resultado = hex(resultado).upper()
                print(f"Resultado: {resultado:>10} (decimal) → {hex_resultado:>8} (hexadecimal)")
            
            print("-" * 60 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n" + "=" * 60)
            print("Programa interrompido pelo usuário. Até logo!")
            print("=" * 60)
            break
        except Exception as e:
            print(f"\nErro: {e}\n")


if __name__ == '__main__':
    main()

