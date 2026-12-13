"""
Description:

In Math, an improper fraction is a fraction where the numerator (the top number) is greater than or equal to the denominator (the bottom number) For example: 5/3 (five third).

A mixed numeral is a whole number and a fraction combined into one "mixed" number. For example: 1 1/2 (one and a half) is a mixed numeral.
Task

Write a function convertToMixedNumeral to convert the improper fraction into a mixed numeral.

The input will be given as a string (e.g. '4/3').

The output should be a string, with a space in between the whole number and the fraction (e.g. '1 1/3'). You do not need to reduce the result to its simplest form.

For the purpose of this exercise, there will be no 0, empty string or null input value. However, the input can be:

    a negative fraction
    a fraction that does not require conversion
    a fraction that can be converted into a whole number

Example

convertToMixedNumeral('6/2') // '3'
convertToMixedNumeral('74/3') // '24 2/3'
convertToMixedNumeral('-504/26') // '-19 10/26'
convertToMixedNumeral('9/18') // '9/18'


"""

def convert_to_mixed_numeral(parm):
    resultado = ""
    lista=parm.split("/")
    num = int(lista[0])
    den = int(lista[1])
    negativo = False
    if (num<0): negativo = True
        
    if (int(abs(num))<den): 
        resultado = parm
    elif (num % den == 0):
        resultado = str(int(num/den))
    else:
        division = int(num/den)
        resto = abs(num) % den
        resultado = f"{division} {resto}/{den}"

    return resultado

text="1/1"
prueba = convert_to_mixed_numeral(text)
expected="1"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
# print(prueba)
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text="10/10"
prueba = convert_to_mixed_numeral(text)
expected="1"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text="900/10"
prueba = convert_to_mixed_numeral(text)
expected="90"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='6/2'
prueba = convert_to_mixed_numeral(text)
expected="3"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='9920/124'
prueba = convert_to_mixed_numeral(text)
expected="80"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='9/77'
prueba = convert_to_mixed_numeral(text)
expected='9/77'
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='-504/26'
# print(abs(-504) % 26) # cuidado con los restos negativos que no lo realiza correctamente python
prueba = convert_to_mixed_numeral(text)
# print(abs(-504)%26)
expected='-19 10/26'
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='-6/8'
# print(abs(-504) % 26) # cuidado con los restos negativos que no lo realiza correctamente python
prueba = convert_to_mixed_numeral(text)
expected='-6/8'
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='-64/8'
# print(abs(-64) % 8) # cuidado con los restos negativos que no lo realiza correctamente python
prueba = convert_to_mixed_numeral(text)
expected='-8'
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()


# alternativa com num,den = map(int, param.split('/'))
def convert_to_mixed_numeral2(parm):
    num, den = list(map(int,parm.split('/')))
    if abs(num)<abs(den):
        return parm
    if num%den==0:
        return str(num//den)
    return f'{int(num/den)} {abs(num)-den*(abs(num)//den)}/{den}'

text="1/1"
prueba = convert_to_mixed_numeral2(text)
expected="1"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
# print(prueba)
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text="10/10"
prueba = convert_to_mixed_numeral2(text)
expected="1"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text="900/10"
prueba = convert_to_mixed_numeral2(text)
expected="90"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='6/2'
prueba = convert_to_mixed_numeral2(text)
expected="3"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='9920/124'
prueba = convert_to_mixed_numeral2(text)
expected="80"
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='9/77'
prueba = convert_to_mixed_numeral2(text)
expected='9/77'
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='-504/26'
# print(abs(-504) % 26) # cuidado con los restos negativos que no lo realiza correctamente python
prueba = convert_to_mixed_numeral2(text)
# print(abs(-504)%26)
expected='-19 10/26'
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='-6/8'
# print(abs(-504) % 26) # cuidado con los restos negativos que no lo realiza correctamente python
prueba = convert_to_mixed_numeral2(text)
expected='-6/8'
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()

text='-64/8'
# print(abs(-64) % 8) # cuidado con los restos negativos que no lo realiza correctamente python
prueba = convert_to_mixed_numeral2(text)
expected='-8'
print(f"Comprobando método convert_to_mixed_numeral: {text} ")
print("Resultado correcto") if (prueba == expected) else  print(f"Resultado esperado: {expected}")
print()