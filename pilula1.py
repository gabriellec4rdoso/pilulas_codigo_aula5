def validarSenha(s):
    temNumero = False
    temMaiuscula = False
    for c in s:
        if c == ' ':
            return 'Senha invalida, não pode ter espaços'
        if c >= '0' and c <= '9':
            temNumero = True
        if c >= 'A' and c <= 'Z':
            temMaiuscula = True   
            
    if not temNumero:
        return 'Senha invalida, precisa de um num. pelo menos'
    
    if not temMaiuscula:
        return 'Senha invalida, precisa letra maiuscula'
    return  'Senha valida'
                
#main
senha = input('Digite a senha: ')
r = validarSenha(senha)
print(r)