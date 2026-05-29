import time
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import requests
from bs4 import BeautifulSoup

# ==================== CONFIGURAÇÕES CRIPTOGRAFADAS ====================
EMAIL_REMETENTE = "martinhopinto1996@gmail.com"
SENHA_REMETENTE = "yqvapmpyygecahds"
EMAIL_DESTINATARIO = "martinhopinto1996@hotmail.com"

# Link do Portal de Agendamento da VFS Angola para Portugal
URL_VFS = "https://visa.vfsglobal.com/ago/pt/prt/login" 
# =======================================================================

def enviar_email(mensagem_corpo):
    print("📧 Enviando notificação por e-mail...")
    try:
        msg = MIMEMultipart()
        msg["From"] = EMAIL_REMETENTE
        msg["To"] = EMAIL_DESTINATARIO
        msg["Subject"] = "🚨 VFS Portugal: Vagas Disponíveis!"
        msg.attach(MIMEText(mensagem_corpo, "plain"))

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_REMETENTE, SENHA_REMETENTE)
        server.sendmail(EMAIL_REMETENTE, EMAIL_DESTINATARIO, msg.as_string())
        server.quit()
        print("✅ E-mail enviado com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao enviar e-mail: {e}")

def verificar_vagas():
    print("🌐 Conectando à VFS Global...")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Linux; Android 10; Mobile) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Mobile Safari/537.36'
    }
    
    try:
        resposta = requests.get(URL_VFS, headers=headers, timeout=15)
        soup = BeautifulSoup(resposta.text, 'html.parser')
        texto_da_pagina = soup.get_text()

        # Frases de controle do sistema
        frase_sem_vaga = "Não há vagas disponíveis"
        frase_erro_slots = "Nenhum slot disponível"

        if frase_sem_vaga in texto_da_pagina or frase_erro_slots in texto_da_pagina:
            print("😔 Nenhuma vaga encontrada no momento.")
        else:
            print("🎉 Atenção! O site mudou. Pode haver vagas abertas!")
            corpo_mensagem = "Bot VFS Ligado: Verifique o site da VFS agora mesmo, houve mudanças na página de vistos de Portugal!"
            enviar_email(corpo_mensagem)
            
    except Exception as e:
        print(f"💥 Erro de conexão (sem internet ou site fora do ar): {e}")

if __name__ == "__main__":
    print("🤖 Bot VFS para Telemóvel Iniciado.")
    while True:
        verificar_vagas()
        print("⏳ Aguardando 15 minutos para a próxima checagem...")
        time.sleep(900)
