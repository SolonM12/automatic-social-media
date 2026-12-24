import os
import shutil


pasta_atual = os.path.dirname(os.path.abspath(__file__)) 

def publicado(rede_social,post,status):
    post_agendado = os.path.abspath(os.path.join(pasta_atual,'..','posts','scheduled',rede_social,post))
    pasta_publicados = os.path.abspath(os.path.join(pasta_atual,'..','posts','published'))
    pasta_insucesso = os.path.abspath(os.path.join(pasta_atual,'..','posts','failed'))
    
    if status == "failed":
        shutil.move(post_agendado, pasta_insucesso)
        print("o post foi movido para lista de falhas com sucesso")
    else:
        shutil.move(post_agendado,pasta_publicados)
        print("O post foi movido para publicado com sucesso")

publicado('linkedin','Linkedin-Teste','sucesso')