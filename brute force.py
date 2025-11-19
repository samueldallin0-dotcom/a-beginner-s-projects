import hashlib
import string

hash_alvo = "03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4"

caminho = r"C:\Users\Usuário\Downloads\Minha jornada\Projetos\rockyou.txt"

print("\n === INICIANDO PESQUISA ===")

try:
    with open(caminho, "r", encoding="latin-1") as arquivo:
        for linha in arquivo:
            palavra = linha.strip()

            hash_teste = hashlib.sha256(palavra.encode()).hexdigest()
            print(f"Testando: {palavra} -> {hash_teste}")

            if hash_teste == hash_alvo:
                print("\n Senha Encontrada:", palavra)
                exit()
    
    print("\n Nenhuma senha bateu no rockyou.txt")
except FileNotFoundError:
    print("Erro: rockyou.txt não encontrado. Verifique caminho")


