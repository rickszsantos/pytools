import qrcode
import os


def gerar_qrcode(url):
    qr = qrcode.make(url)
    return qr



def salvar_qrcode(qr, nome_arquivo):
    if not os.path.exists("Qrcode-testes"):
            os.makedirs("Qrcode-testes")

    qr.save(f"Qrcode-testes/{nome_arquivo}.png")

    return True






url = input("Digite a URL para gerar o QR Code: ").strip()

if not url.startswith("http://") and not url.startswith("https://"):
    print("URL inválida. Certifique-se de incluir 'http://' ou 'https://'.")
    exit()


qr = gerar_qrcode(url)

if (input("Deseja salvar o QR Code gerado? (s/n): ").strip().lower() in ["s", "sim"]):
    nome = input("Digite o nome do arquivo: ").strip(' !@#$%^&*;:,./<>?`~-=_+')
    
    
    # nome = false
    if not nome:
        print("Nome do arquivo não pode ser vazio.")
        exit()


    salvo = salvar_qrcode(qr, nome)
    if salvo:
        print(f"QR Code salvo com sucesso em 'Qrcode-testes/{nome}.png'.")


if (input("Deseja exibir o QR Code gerado? (s/n): ").strip().lower() in ["s", "sim"]):
    qr.show()



