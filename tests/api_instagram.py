from dotenv import load_dotenv
import os
import sys 
import time
import requests


API="https://graph.facebook.com/v27.0"

# Provisório, pode melhorar
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_post= os.path.join(pasta_atual,"..","posts","scheduled","instagram","teste")
arquivo_legenda = os.path.join(pasta_post,"legenda.txt")
arquivo_midia= os.path.join(pasta_post,"urlPost.txt")

with open(arquivo_legenda,"r",encoding="utf-8") as arquivo:
    LEGENDA= arquivo.read().strip()

with open(arquivo_midia,"r",encoding="utf-8") as arquivo:
    MIDIA= arquivo.read().strip()

def ler_token():
    # Lê o INSTAGRAM_TOKEN do arquivo .env que está na mesma pasta
    caminho = os.path.join(pasta_atual,"..",".env")
    load_dotenv(caminho, encoding="utf-8-sig")
    token = os.getenv("INSTAGRAM_URL_TOKEN")
    if not token:
        sys.exit("Não achei INSTAGRAM_URL_TOKEN no arquivo .env.")
    return token

def chamar(metodo, rota, token, **parametros):
    #Requisição a api da meta
    resposta = requests.request(
        metodo,
        f"{API}/{rota}",
        headers={"Authorization": f"Bearer {token}"},
        timeout=60,
        **parametros,
    )
    dados = resposta.json()
    if not resposta.ok or "error" in dados:
        sys.exit(f"A Meta retornou um erro: {dados.get('error', dados)}")
    return dados


def main():
    if not MIDIA.startswith("https://"):
        sys.exit("Coloque o link da imagem ou do vídeo em URL_DA_MIDIA.")

    token = ler_token()

    # 1. Descobrir qual é a conta do Instagram
    
    contas = chamar(
        "GET", "me/assigned_instagram_accounts", token,
        params={"fields": "id,username"},
    )["data"]
    
    if not contas:
        sys.exit("Token expirado, ou nenhuma conta do Instagram ligada a este token.")
    conta = contas[0]

    pergunta = f"Deseja realmente publicar em @{conta['username']}? (s/n) "
    
    if input(pergunta).strip().lower() != "s":
        sys.exit("Cancelado.")

    # 2. Preparar o post || futuramente extender para outras midias como stories, carrossel etc.
    
    if MIDIA.split("?")[0].lower().endswith((".mp4", ".mov")):
        midia = {"media_type": "REELS", "video_url": MIDIA}
    
    else:
        midia = {"image_url": MIDIA}

    post = chamar(
        "POST", f"{conta['id']}/media", token,
        data={**midia, "caption": LEGENDA},
    )

    # 3. Esperar a Meta processar o arquivo (a cada 5 segundos fará uma verificação por até 60 vezes [5 minutos])
    for _ in range(60):
        situacao = chamar(
            "GET", post["id"], token, params={"fields": "status_code"}
        )["status_code"]

        if situacao == "FINISHED":
            break

        if situacao in ("ERROR", "EXPIRED"):
            sys.exit(f"O arquivo não foi aceito: {situacao}")
        time.sleep(5)

    else:
        sys.exit("A Meta demorou demais. Tente de novo.")
# 4. Publicar
    publicado = chamar(
        "POST", f"{conta['id']}/media_publish", token,
        data={"creation_id": post["id"]},
    )
    print(f"Publicado! ID do post: {publicado['id']}")

# 5. Mover os arquivos de scheduled, para published quando a classe for criada.



if __name__ == "__main__":
    main()