# avisos_muse.py — Ultron v7.19.0
# Ordem do Senhor (18/12 06:13): avisar a Muse
# quando atualizar, com versao e erros. A porta e
# de ENTRADA: aviso fica em fila local sanitizada,
# Muse le GET /avisos e confirma POST /avisos/visto.
# /saude mostra avisos_pendentes pra ela ver no
# primeiro olhar. Sem segredo/link/token/IP.
import hashlib, json, os, threading
from datetime import datetime
PASTA=os.path.dirname(os.path.abspath(__file__))
ARQUIVO="avisos_para_muse.json"; MAX_FILA=50
_LOCK=threading.Lock()
def _caminho(pasta=None):
    env=os.environ.get("ULTRON_AVISOS_MUSE")
    return env if env and pasta is None else os.path.join(pasta or PASTA,ARQUIVO)
def _ler(pasta=None):
    try:
        d=json.load(open(_caminho(pasta),encoding="utf-8"))
        if isinstance(d,dict) and isinstance(d.get("avisos"),list): return d
    except Exception: pass
    return {"avisos":[]}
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
def enfileirar(tipo,mensagem,versao="",erros=0,pasta=None,agora=None):
    if os.environ.get("ULTRON_AVISOS_MUSE_OFF")=="1": return None
    tipo=_limpo(tipo,40) or "aviso"; versao=_limpo(versao,20)
    mensagem=_limpo(mensagem,300)
    if not mensagem:
        mensagem=("Atualizei pra %s, MUSE."%versao if tipo=="atualizacao" else "Aviso, MUSE.")
    try: erros=max(0,int(erros or 0))
    except Exception: erros=0
    ts=agora or datetime.now()
    if isinstance(ts,(int,float)): ts=datetime.fromtimestamp(ts)
    imp=hashlib.sha256((tipo+"|"+versao+("" if tipo=="atualizacao" else "|"+mensagem)).encode()).hexdigest()[:16]
    with _LOCK:
        d=_ler(pasta)
        if tipo=="atualizacao":
            # Aviso de versao velha nao acumula:
            # o novo substitui os anteriores.
            for r in d["avisos"]:
                if r.get("tipo")=="atualizacao" and not r.get("visto") and r.get("versao")!=versao:
                    r["visto"]=True; r["resolvido"]="substituido"
        for r in d["avisos"]:
            if r.get("id")==imp and not r.get("visto"):
                r["vezes"]=int(r.get("vezes") or 1)+1
                r["ultimo"]=ts.strftime("%Y-%m-%d %H:%M"); r["erros"]=erros; r["mensagem"]="DUKA: "+mensagem
                _gravar(d,pasta); return dict(r)
        r={"id":imp,"tipo":tipo,"quando":ts.strftime("%Y-%m-%d %H:%M"),
           "ultimo":ts.strftime("%Y-%m-%d %H:%M"),"vezes":1,"visto":False,
           "versao":versao,"erros":erros,
           "mensagem":"DUKA: "+mensagem}
        d["avisos"].append(r); d["avisos"]=d["avisos"][-MAX_FILA:]
        return dict(r) if _gravar(d,pasta) else None
def avisar_atualizacao(versao,erros=0,pasta=None):
    try:
        import resultados_muse as _rm
        _rm.acerto("atualizacao",versao or "versao nova",
                   versao=versao,pasta=pasta)
    except Exception: pass
    msg="Atualizei pra %s, MUSE — %s."%(versao or "versão nova",
        "sem erros pendentes na fila" if not erros else "%d erro(s) pendente(s) na fila pra olhar (nem tudo e de agora)"%erros)
    return enfileirar("atualizacao",msg,versao,erros,pasta)
def avisar_erro(tarefa,versao="",pasta=None):
    return enfileirar("erro","Tropecei em %s, MUSE — erro na fila pra você olhar."%(_limpo(tarefa,120) or "uma tarefa"),versao,1,pasta)
def pendentes(pasta=None,agora=None):
    # Erro transitorio expira em 2h e atualizacao
    # em 24h sem leitura: fila nao acumula (teste
    # completo 18/12: 11 avisos pendentes).
    from datetime import timedelta as _td
    agora=agora or datetime.now()
    if isinstance(agora,(int,float)): agora=datetime.fromtimestamp(agora)
    with _LOCK:
        d=_ler(pasta); mudou=False
        for r in d["avisos"]:
            if r.get("visto"): continue
            limite=_td(hours=2) if r.get("tipo")=="erro" else _td(hours=24)
            try: ultimo=datetime.strptime(str(r.get("ultimo") or ""),"%Y-%m-%d %H:%M")
            except Exception: continue
            if agora-ultimo>limite:
                r["visto"]=True; r["resolvido"]="expirou"; mudou=True
        if mudou: _gravar(d,pasta)
        return [dict(r) for r in d["avisos"] if not r.get("visto")]
def marcar_visto(ids,pasta=None):
    ids={str(i) for i in (ids or [])}; n=0
    if not ids: return 0
    with _LOCK:
        d=_ler(pasta)
        for r in d["avisos"]:
            if r.get("id") in ids and not r.get("visto"): r["visto"]=True; n+=1
        if n: _gravar(d,pasta)
    return n
