# texto_comum.py — Ultron v7.12.9
# v7.12.9 (auditoria do Senhor: destrinchar e
# retirar duplicado): _sem_acento existia identico
# em 35 modulos; agora mora aqui, um so.
import unicodedata


def sem_acento(texto):
    t = unicodedata.normalize("NFKD", str(texto or ""))
    return "".join(c for c in t
                   if not unicodedata.combining(c))
