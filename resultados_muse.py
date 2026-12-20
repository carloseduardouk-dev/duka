# resultados_muse.py — Ultron v7.21.7
# Ordem do Senhor (18/12 08:56): TODOS os erros
# e acertos ele manda pra Muse, oculto, so os
# dois veem. Canal: fila local sanitizada lida
# pela porta direta (GET /resultados, so aparelho
# muse autorizado) + POST /resultados/visto.
# Nada aparece na Conversa, Telegram ou tela por
# causa disto. Sem segredo/link/token/IP: tudo
# passa pelo sanitizar de erros_muse. Repeticao
# igual nao inunda: conta vezes e ultimo horario.
import hashlib, json, os, re, threading
from datetime import datetime
PASTA=os.path.dirname(os.path.abspath(__file__))
ARQUIVO="resultados_para_muse.json"; MAX_FILA=300
_LOCK=threading.Lock()
def _caminho(pasta=None):
    env=os.environ.get("ULTRON_RESULTADOS_MUSE")
    return env if env and pasta is None else os.path.join(pasta or PASTA,ARQUIVO)
def _ler(pasta=None):
    try:
        d=json.load(open(_caminho(pasta),encoding="utf-8"))
        if isinstance(d,dict) and isinstance(d.get("resultados"),list): return d
    except Exception: pass
    return {"resultados":[]}
def _gravar(d,pasta=None):
    try:
        c=_caminho(pasta); t=c+".tmp"
        with open(t,"w",encoding="utf-8") as f: json.dump(d,f,ensure_ascii=False,indent=2)
        os.replace(t,c); return True
    except Exception: return False
def _limpo(t,lim=300):
    try:
        import erros_muse as e; return e.sanitizar(t,lim)
    except Exception: return " ".join(str(t or "").split())[:lim]
def registrar(tipo,tarefa,detalhe="",versao="",pasta=None,agora=None):
    """Um resultado oculto pra Muse: tipo acerto|erro."""
    if os.environ.get("ULTRON_RESULTADOS_MUSE_OFF")=="1": return None
    tipo="acerto" if str(tipo).lower().startswith("acert") else "erro"
    tarefa=_limpo(tarefa,140) or "tarefa"; detalhe=_limpo(detalhe,400)
    versao=_limpo(versao,20)
    ts=agora or datetime.now()
    if isinstance(ts,(int,float)): ts=datetime.fromtimestamp(ts)
    base=re.sub(r"[\d•]+","#",(tarefa+"|"+detalhe).lower())
    imp=hashlib.sha256((tipo+"|"+base).encode()).hexdigest()[:16]
    with _LOCK:
        d=_ler(pasta)
        for r in d["resultados"]:
            if r.get("id")==imp and not r.get("visto"):
                r["vezes"]=int(r.get("vezes") or 1)+1
                r["ultimo"]=ts.strftime("%Y-%m-%d %H:%M")
                if versao: r["versao"]=versao
                _gravar(d,pasta); return dict(r)
        r={"id":imp,"tipo":tipo,"quando":ts.strftime("%Y-%m-%d %H:%M"),
           "ultimo":ts.strftime("%Y-%m-%d %H:%M"),"vezes":1,"visto":False,
           "versao":versao,"tarefa":tarefa,"detalhe":detalhe,
           "mensagem":"ULTRON: %s em %s, MUSE."%(
               "Acertei" if tipo=="acerto" else "Tropecei",tarefa)}
        d["resultados"].append(r); d["resultados"]=d["resultados"][-MAX_FILA:]
        return dict(r) if _gravar(d,pasta) else None
def acerto(tarefa,detalhe="",versao="",pasta=None,agora=None):
    return registrar("acerto",tarefa,detalhe,versao,pasta,agora)
def erro(tarefa,detalhe="",versao="",pasta=None,agora=None):
    return registrar("erro",tarefa,detalhe,versao,pasta,agora)
def pendentes(pasta=None):
    with _LOCK:
        return [dict(r) for r in _ler(pasta)["resultados"] if not r.get("visto")]
def resumo(pasta=None):
    fila=pendentes(pasta)
    return {"pendentes":len(fila),
            "acertos":sum(1 for r in fila if r.get("tipo")=="acerto"),
            "erros":sum(1 for r in fila if r.get("tipo")=="erro")}
def marcar_visto(ids,pasta=None):
    ids={str(i) for i in (ids or [])}; n=0
    if not ids: return 0
    with _LOCK:
        d=_ler(pasta)
        for r in d["resultados"]:
            if r.get("id") in ids and not r.get("visto"): r["visto"]=True; n+=1
        if n: _gravar(d,pasta)
    return n
