"""Foreign Ministry code of 1920: values read from the clear drafts 140663 and 140664 (ATG/CX005/026-027, 25 May 1920),
compared with the 125 values of lane mpr (22 Dec). Writes keys_1920.json."""
import json, os
T = """30570 referência ao assunto;70169 telegrama de V.Exa;95559 convém;57595 enviar;61506 nota;74278 Foreign Office;83260 aditamento;57446 minhas
92342 anteriores;30979 instando;20562 decisão;68441 carregamento;25945 destinado;38856 companhia;82198 gás;90945 desviado;87584 Itália;36562 declaração
79559 control-;64411 -l-;11228 -er(s);77278 forem;48900 verdadeiros;57238 consultem;25086 coronel;82662 Lucas;46544 carvão
69574 ministro dos Negócios Estrangeiros;63399 já;17695 telegrafou;95305 Lisboa;74458 aconselhando;69404 rápida;33792 proposta;30658 Estados Unidos
54408 peço a V.Exa;99925 procure saber;98419 foi;07539 exportado;49009 Portugal;88479 mês corrente;59656 algum;30611 quantidade
33268 segundo;35336 depre-;63591 -endo;99250 de;73108 informações;38900 verbais;49574 ministro de Portugal em Londres;75681 situação;60471 melhor
41776 -e;35376 em;33691 resultado;78714 diligências;81114 que;24635 ele;23851 fazendo;70898 junto;00224 a;67261 parte;45629 execut-;25972 -oria;99701 na qual
55902 não poderá;94178 intervir;56571 actualmente;04078 quem;60665 obtém;92776 é;09050 paga;91330 depois;64348 emprega;38229 locais;59108 influência(s)
62129 argumentos;84962 ordem;56534 material;62550 conseguir;44196 que se;88620 dê;71309 navios;64441 carregados;29945 destino;60761 desejado;04335 geral
39391 forn-;40782 -ece-;95168 -dores;59848 preferem;36629 executar;14958 últimos;92961 contratos;91501 preços;00762 mais;68635 elevados;72348 empregam
50726 detrimento;25629 execução;92885 França;75628 estabeleceram;64391 fortes;06299 organizações;90468 superintend-;53194 operações;05732 coordenando
20392 acção;80806 política;33182 governo;86595 envie;11519 Inglaterra;23249 pessoas competentes;36051 represent-;80628 estabelecimentos;53009 portugueses
22444 necessitados;95852 munidas;91609 poderes;05372 fundos;30866 suficientes;60791 trabalhar-;75552 -ão;01620 de acordo com;26815 tratando;67994 puramente
25208 comercial;89191 legação de Portugal;47902 não pode;95395 nem;02882 deve;04081 recusado;08092 pelo;10422 agente;56708 excessivamente;28765 miúdo
69865 parece;51448 muito;93565 grave;18426 melhorar;46098 exige;19071 sobretudo;58269 interessados;81148 se;89192 ocup-;79705 compras;68481 concorrendo
58454 mercado;97934 inteligência;48042 zelo;93764 cuidado;33296 simples;27208 comerciantes;16522 particulares;61501 precisam;68665 obter;80975 qualquer
66454 mercadoria;56882 deve saber;23005 por telegrama
94191 legação de Londres;41762 major;43302 Fern-;28228 -andes;21718 recebeu;35648 importante;44391 fornecimento;53271 julgo que;64781 tomar"""
new = {}
for p in T.replace("\n", ";").split(";"):
    g, w = p.split(" ", 1); assert len(g) == 5 and g not in new, p; new[g] = w
old = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../hunt_2026-12-22/mpr/keys.json"), encoding="utf8"))["foreign_ministry_1920"]
sh = [(g, old[g], new[g]) for g in new if g in old]
if __name__ == "__main__":
    print(len(new), "values;", len(sh), "already known:", sh); print("joint list", len({**old, **new}))
    json.dump({"note": "Read from the clear drafts 140663 and 140664, with the groups written above the words. In 140664 carvão is also written 45544, twice, probably a slip for 46544. A line under several words shows that one group covers them. 35336, 75552 and 67994 are corrected on the page and uncertain.", "values": new}, open("keys_1920.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
