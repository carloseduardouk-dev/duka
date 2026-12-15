# Catálogo de vozes pt-BR — v7.7.5 (baixa de verdade)

Pesquisa pública (sem login, sem baixar/instalar nada de terceiros)
pedida pelo Senhor: "GitHub todos modelos voz possíveis". Crédito a
cada projeto; nenhum código de terceiros copiado. Tamanhos são
aproximados do modelo (sem o ambiente Python, que pesa mais).
Peso julgado pro PC dele: AMD A10 / GT 730 / 8 GB, Linux Mint.

## Pronto pra testar (integrado no Ultron)

Masculinas graves/mordomo primeiro, femininas junto (filtro
Todas/Masculinas/Femininas na aba Ultron > Voz > Mordomo).

| Voz | Motor | pt-BR | Tamanho | Licença | Peso | Fonte |
|---|---|---|---|---|---|---|
| Faber, Cadu, Jeff (medium), Edresson (low) | Piper local | sim, masculinas | ~63 MB cada | vozes CC0/CC BY (por voz) | leve | https://https://github.com/rhasspy/piper + https://huggingface.co/rhasspy/piper-voices |
| Antonio | Edge TTS (nuvem) | sim, masculina | ambiente ~35 MB | serviço Microsoft | leve no PC | https://pypi.org/project/edge-tts/ |
| Francisca, Thalita Multi | Edge TTS (nuvem) | sim, femininas | ambiente ~35 MB | serviço Microsoft | leve no PC | idem (ThalitaNeural aposentada pelo serviço) |
| Alex (pm_alex), Santa (pm_santa) | Kokoro local | sim, masculinas | ~550 MB o motor (modelos 326+28 MB + ambiente) | Apache-2.0 (Kokoro-82M) | pesado no A10 | https://https://github.com/thewh1teagle/kokoro-onnx/releases |
| Dora (pf_dora) | Kokoro local | sim, feminina | ~550 MB o motor | Apache-2.0 | pesado no A10 | idem |

Honesto: **Piper pt-BR oficial só tem essas 4 masculinas** (conferido
no VOICES.md do rhasspy/piper e na pasta pt/pt_BR do piper-voices;
pt_PT-tugão é Portugal, fora). Feminina local é a Dora do Kokoro;
femininas leves são as do Edge (nuvem: o texto sai do PC).
Baixar = 2 cliques com tamanho (nada baixa sozinho, descoberta no
PC antes), fonte oficial https, tamanho e sha256 publicado
conferidos — falha limpa o parcial e confessa, nunca finge
instalada. Desinstalar remove só aquele modelo/motor gerenciado;
voz/motor **em uso não desinstala** (troca antes). Testar não
troca nem salva; rodapé fixo Testar/Salvar sempre visível embaixo
da aba Ultron > Voz.

## Fora do catálogo: indisponível com motivo (sem botão Baixar)

| Motor | pt-BR | Tamanho aprox. | Licença | Peso no PC dele | Fonte |
|---|---|---|---|---|---|
| MMS-TTS português (Meta) | português (por) | ~145 MB (ONNX quant. ~38 MB) | CC-BY-NC 4.0 | leve/médio CPU | https://github.com/facebookresearch/fairseq (examples/mms); modelo facebook/mms-tts-por |
| eSpeak NG | sim | poucos MB | GPL-3.0 | levíssimo, voz robótica | https://github.com/espeak-ng/espeak-ng |
| sherpa-onnx (runtime ONNX) | pelos modelos Piper/VITS/Kokoro | ~50 MB + modelo | Apache-2.0 | leve CPU | https://github.com/k2-fsa/sherpa-onnx |
| Piper1 (fork OHF-Voice) | pelas vozes Piper | ~90 MB | GPL-3.0 | leve | https://github.com/OHF-Voice/piper1-gpl |
| Chatterbox Multilingual (pack pt-BR) | sim | ~2 GB (500M) | MIT | pesado demais (GPU); projeto aposentado em 2026, sem manutenção | https://github.com/resemble-ai/chatterbox |
| Coqui XTTS-v2 | sim (17 idiomas) | ~1,9–2,1 GB | CPML não-comercial | pesado demais | https://github.com/coqui-ai/TTS |
| F5-TTS | oficial EN/ZH; pt só fine-tune da comunidade | ~1,3 GB+ | código MIT, pesos CC-BY-NC | pesado demais (GPU) | https://github.com/SWivid/F5-TTS |
| Bark (Suno) | sim (presets pt) | ~8 GB (small) | MIT | pesado demais | https://github.com/suno-ai/bark |
| MeloTTS (MyShell) | **não** (EN/ES/FR/ZH/JP/KR) | ~200 MB | MIT | leve CPU | https://github.com/myshell-ai/MeloTTS |
| StyleTTS2 | **não** (inglês pronto) | ~500 MB | MIT (código) | pesado (GPU) | https://github.com/yl4579/StyleTTS2 |

Quando um desses for integrado um dia: mesmo ritual — tamanho antes,
2 cliques com o sim dele, um por vez, testar sem trocar, desinstalar
só o gerenciado, licença respeitada (CC-BY-NC/CPML = uso não
comercial; GPL = código derivado segue GPL).
