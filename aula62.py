cpf_usuario = '746.824.890-70' \
    .replace('.', '') \
    .replace('-', '')
nove_digitos = cpf_usuario[:9]
contagem_regressiva = 10

resultado = 0
for digito in nove_digitos:
    resultado += int(digito) * contagem_regressiva
    contagem_regressiva -= 1
digito_1 = (resultado *10) % 11
digito_1 = digito_1 if digito_1 <= 9 else 0

dez_digito = nove_digitos + str(digito_1)
contagem_regressiva_2 = 11

resultador_digito_2 = 0
for digito in dez_digito:
    resultador_digito_2 += int(digito) * contagem_regressiva_2
    contagem_regressiva_2 -= 11
digito_2 =((contagem_regressiva_2 * 10) % 11)
digito_2 = digito_2 if digito_2 <= 9 else 0

cpf_gerado = f'{nove_digitos}{digito_1}{digito_2}'
if cpf_usuario == cpf_gerado:
    print(f'{cpf_usuario} é válido')
else:
    print('CPF inválido')

