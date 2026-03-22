import imaplib
from dotenv import load_dotenv
import os

load_dotenv()

def testar_conexao():
    try:
        conn = imaplib.IMAP4_SSL(
            os.getenv("IMAP_HOST"),
            int(os.getenv("IMAP_PORT"))
        )
        conn.login(
            os.getenv("IMAP_USER"),
            os.getenv("IMAP_PASSWORD")
        )
        print("✅ Conexão com Gmail OK!")
        conn.logout()
    except Exception as e:
        print(f"❌ Erro: {e}")

if __name__ == "__main__":
    testar_conexao()