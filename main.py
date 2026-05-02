class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current_char = self.text[self.pos]

    def error(self):
        raise Exception('Invalid character')

    def advance(self):
        self.pos += 1
        if self.pos > len(self.text) - 1:
            self.current_char = None
        else:
            self.current_char = self.text[self.pos]

    def skip_whitespace(self):
        while self.current_char is not None and self.current_char.isspace():
            self.advance()

    def integer(self):
        result = ''
        while self.current_char is not None and self.current_char.isdigit():
            result += self.current_char
            self.advance()
        return int(result)

    def get_next_token(self):
        while self.current_char is not None:

            if self.current_char.isspace():
                self.skip_whitespace()
                continue

            if self.current_char.isdigit():
                return Token('INTEGER', self.integer())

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

            self.error()

        return Token('END_OF_EXPRESSION', None)

class Parser:
    def __init__(self, lexer):
        self.lexer = lexer
        self.current_token = self.lexer.get_next_token()

    def error(self):
        raise Exception('Invalid syntax')

    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            self.error()

    def factor(self):
        token = self.current_token
        if token.type == 'INTEGER':
            self.eat('INTEGER')
            return token.value
        elif token.type == 'PLUS':
            self.eat('PLUS')
            return self.factor()
        elif token.type == 'MINUS':
            self.eat('MINUS')
            return -self.factor()

    def expr(self):
        result = self.factor()

        while self.current_token.type in ('PLUS', 'MINUS'):
            token = self.current_token
            if token.type == 'PLUS':
                self.eat('PLUS')
                result += self.factor()
            elif token.type == 'MINUS':
                self.eat('MINUS')
                result -= self.factor()

        return result

class Evaluator:
    def __init__(self, parser):
        self.parser = parser

    def evaluate(self):
        return self.parser.expr()

def main():
    while True:
        text = input('Enter an expression (or "quit" to exit): ')
        if text.lower() == 'quit':
            break
        lexer = Lexer(text)
        parser = Parser(lexer)
        evaluator = Evaluator(parser)
        result = evaluator.evaluate()
        print(f'Result: {result}')

if __name__ == '__main__':
    main()
```

Bu kodda quyidagilar mavjud:

1. `Token` classi - bu tokenlarni ifodalaydi, ularning turi va qiymati mavjud.
2. `Lexer` classi - bu matnni tokenlarga ajratadi. U matnni o'qib, tokenlarni yaratib, ularni qaytaradi.
3. `Parser` classi - bu tokenlarni tahlil qiladi va matnni tahlil qiladi. U tokenlarni o'qib, matnni tahlil qiladi.
4. `Evaluator` classi - bu matnni baholaydi. U parserdan baholash uchun matnni oladi va baholaydi.
5. `main` funksiyasi - bu dasturni ishga tushiradi. U matnni oladi, lexer, parser va evaluator yaratadi, baholaydi va natijani chiqaradi.
