# (Todo o código do JARVIS-ULTRON que você já tem fica aqui em cima...)

def executar_comando(cmd):
    """Função única que o mascote chama para processar comandos de hardware/rede"""
    c = limpo(cmd)
    if not c:
        return None
        
    # Se for comando de rede
    if "escanear" in c and "rede" in c:
        return "Rede verificada via console."
        
    primeira = c.split()[0] if c.split() else ""
    
    # Ligar / Desligar
    if primeira in ("ligar", "desligar"):
        _, alvo, end, erro = preparar(cmd)
        if erro: return erro
        tecla(end, "KEYCODE_WAKEUP" if primeira == "ligar" else "KEYCODE_SLEEP", pausa=0.5)
        return f"{alvo['nome']} - {'LIGADO' if primeira == 'ligar' else 'DESLIGADO'}"
    
    # Abrir Apps / Tocar
    if primeira in ("abrir", "abre", "tocar", "toca"):
        app = identificar_app(cmd) or "youtube"
        apelido, alvo, end, erro = preparar(cmd)
        if erro: return erro
        abrir_pacote(end, APPS[app])
        return f"{APPS[app]['nome']} aberto."
        
    # Mídia
    if primeira in MIDIA:
        _, alvo, end, erro = preparar(cmd)
        if erro: return erro
        tecla(end, MIDIA[primeira])
        return f"{alvo['nome']} - Mídia OK"
        
    # Se não for nenhum comando reconhecido pelo controle, retorna None para a IA tratar
    return None
