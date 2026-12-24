"""Publica um post com imagem no LinkedIn (teste)."""

import os
import sys

import requests
from dotenv import load_dotenv

API = "https://api.linkedin.com/v2"

pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_post= os.path.join(pasta_atual,"..","posts","scheduled","linkedin","Linkedin-Teste")
arquivo_legenda = os.path.join(pasta_post,"legenda.txt")
arquivo_midia1= os.path.join(pasta_post,"post.png")
arquivo_midia2= os.path.join(pasta_post,"codigo.png")

with open(arquivo_legenda, encoding="utf-8-sig") as arquivo:
    LEGENDA = arquivo.read().strip()
# Coloque a imagem (JPG ou PNG) na mesma pasta deste arquivo
IMAGEM = [arquivo_midia1,arquivo_midia2]


def main():
    load_dotenv()  # procura o .env nesta pasta e nas de cima
    token = os.getenv("LINKEDIN_URL_TOKEN")
    
    if not token:
        sys.exit("Não achei LINKEDIN_TOKEN no arquivo .env.")
    

    cabecalhos = {"Authorization": f"Bearer {token}"}

    # 1. Descobrir quem é você
    resposta = requests.get(f"{API}/userinfo", headers=cabecalhos, timeout=30)
    if not resposta.ok:
        sys.exit(f"Erro ao ler o perfil ({resposta.status_code}): {resposta.text}")
    perfil = resposta.json()

    pergunta = f"Publicar DE VERDADE como {perfil.get('name')}? (s/n) "
    if input(pergunta).strip().lower() != "s":
        sys.exit("Cancelado.")

    autor = f"urn:li:person:{perfil['sub']}"
    cabecalhos["X-Restli-Protocol-Version"] = "2.0.0"

    # 2. Pedir ao LinkedIn um endereço para enviar a imagem
    assets = []
    for n in IMAGEM:
        pedido = {
            "registerUploadRequest": {
                "recipes": ["urn:li:digitalmediaRecipe:feedshare-image"],
                "owner": autor,
                "serviceRelationships": [{
                    "relationshipType": "OWNER",
                    "identifier": "urn:li:userGeneratedContent",
                }],
            }
        }
        resposta = requests.post(
            f"{API}/assets?action=registerUpload",
            json=pedido, headers=cabecalhos, timeout=30,
        )
        if not resposta.ok:
            sys.exit(f"Erro ao preparar o envio ({resposta.status_code}): {resposta.text}")
        dados = resposta.json()["value"]
        assets.append(dados["asset"])
        endereco = dados["uploadMechanism"][
            "com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest"
        ]["uploadUrl"]

        # 3. Enviar a imagem
        with open(n, "rb") as arquivo:
            resposta = requests.put(
                endereco,
                data=arquivo,
                headers={"Authorization": f"Bearer {token}"},
                timeout=120,
            )
        if not resposta.ok:
            sys.exit(f"Erro ao enviar a imagem ({resposta.status_code}): {resposta.text}")

    # 4. Publicar
    post = {
        "author": autor,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": LEGENDA},
                "shareMediaCategory": "IMAGE",
                "media": [{"status": "READY", "media": a} for a in assets],
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"},
    }
    resposta = requests.post(
        f"{API}/ugcPosts", json=post, headers=cabecalhos, timeout=30
    )
    if resposta.status_code != 201:
        sys.exit(f"Erro ao publicar ({resposta.status_code}): {resposta.text}")
    print(f"Publicado! ID do post: {resposta.headers.get('x-restli-id')}")


if __name__ == "__main__":
    main()