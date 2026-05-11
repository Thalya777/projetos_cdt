'''


'''


import os
import json

ARQUIVO_AGENDAMENTOS = 'agendamentos.json'
ARQUIVO_CLIENTES = 'clientes.json'



def cadastrar_cliente(self,nome, telefone):
            if os.path.exists(ARQUIVO_CLIENTES):
                   with open(ARQUIVO_CLIENTES, 'r') as f:
                        clientes = json.load(f)
            else:
                   clientes = []

            clientes.append({'nome': nome, 'telefone': telefone})

            with open(ARQUIVO_CLIENTES, 'w') as f:
                   json.dump(clientes, f)

def  agendar_servico(self, nome_cliente, telefone_cliente, servico, data_hora):
        if os.path.exists(ARQUIVO_AGENDAMENTOS):
                with open(ARQUIVO_AGENDAMENTOS, 'r') as f:
                        agendamentos = json.load(f)
        else:
          agendamentos = []
          agendamentos.append({ 'nome_cliente': nome_cliente, 'telefone_cliente': telefone_cliente,
                               'servico': servico, 'data_hora': data_hora })
          
