import os #Modulo para interagir com o sistema operacional

#simbolo da empresa reutilizavel
logo = (f'''
{30* '='}
          TudoWeb
{30* '='}''')

def realizar_pesquisas(total_entrevistados): #Função para realizar as pesquisas
    total_excelente = 0
    total_bom = 0
    total_ruim = 0

    os.system('cls') #Limpar a tela
    
    for i in range(total_entrevistados): #inicio do loop
        print(f'''
 {logo}
        
Você está participando de uma pesquisa de opinião
da empresa "TudoWeb", por favor insira as informações!
 ''')
        nome = input('Digite seu nome: ')
        idade = input('Digite a sua idade: ')
        opiniao = int(input(f'''
1 - EXCELENTE
2 - BOM
3 - RUIM
                            
Selecione a sua opinião: '''))

        match opiniao:
            case 1:
                total_excelente += 1
            case 2:
                total_bom += 1
            case 3:
                total_ruim += 1

        os.system('cls') #Limpa a tela antes do proximo entrevistado
    
    return total_excelente, total_bom, total_ruim

print(f'''{logo}
Bem vindo ao sistema de pesquisa de opiniões da TudoWeb!
''')

total_entrevistados = int(input('Qual sera o total de clientes entrevistados?: ')) #Definir total de entrevistados

total_excelente, total_bom, total_ruim = realizar_pesquisas(total_entrevistados) #Chamar função com parametro e receber retorno

#Saida dos resultados
print(f'''
O resultado final das pesquisas resultou em:
      
{30* '='}
Total de respostas "EXELENTE": {total_excelente}
Total de respostas "BOM": {total_bom}
Total de respostas "RUIM": {total_ruim}
{30* '='}''')
