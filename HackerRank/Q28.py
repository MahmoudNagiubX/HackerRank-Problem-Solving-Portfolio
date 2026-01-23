# Regex Substitution
import re
def change_symbols(match):
    if match.group(0) == '&&':
        return 'and'
    else:
        return 'or'
n = int(input())

for _ in range(n):
    line = input()

    pattern = r'(?<= )(&&|\|\|)(?= )'
    print(re.sub(pattern, change_symbols, line))