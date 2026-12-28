"""Mechanical replay for perezromero1918_once (catalogue #12996)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {"K3:j": ["e", "p"], "K5:j": ["o", "s"]}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}

READINGS = {
    "L1_S01": "[e]n esa capital se sirvio usted confiarme una clave f[o]",
    "L1_S02": "mulada por el sr mende[z] a fin de hacer entrega de ella a un sr nawashima quien parece estaba a su vez encargado de transmitir[l]a a las autoridades competentes del gobierno japones ju[n]tamente con su complemento que ha[b]ia sido puesto en manos de este individuo en la ciudad de mexico tratandose de un asunto tan delicado he procurado recabar los mayores y mas fidedignos informes sobre el particular antes de proceder a cumplimentar sus superiores instrucciones informes sobre los cuales doy a us[t]ed cuenta enseguida [h]e [s]a[b]ido q[u]e el sr burns fue a su vez comisionado para entregar a las autoridades japonesas un tanto de la clave del sr mende[z] y que en razon a las condiciones en [q]ue se encontro aqui desde su llegada le fue impos[i]ble desempenar su cometido por cuanto respecta al encargo del [s]r na[w]ashima se que se dirigio al sr mende[z] diciendole [h]aber tenido una entrevista con el ministro imperial de marina y haber hecho entrega de las claves a autoridad japonesa competen[t]e nada de esto es exact[o] el sr na[w]ashima no ha entrevistado ni tiene capacidad para entrevista[r] al ministro de marina y los documentos que se le confiaron los puso en manos de un empleado subalterno del ministerio de marina subt",
    "L1_S03": "[n]iente iheda co",
    "L1_S04": "n la suplica d[e] hacerlos llegar a sus superiores [c]osa que se no h[a] hecho con respecto a este asunto seame permitido llamar la atencion de usted sobre los siguientes particulares en concreto primero parece [q]ue las autoridades japonesas llegar[o]n a cierto acuerdo [c]on el gobierno americano durante la visita del embajador is[h]ii a washington el ano pasado relativo a la prioridad de intereses de japon en china y de los americanos en mexico ambos respectivamente paises propincuos y desde entonces este gobierno parece mostrarse menos favorablemente dispuesto hacia nosotros que de ordinario debido a las circunstancias actuales el asunto del establecimiento de una comunicacion innalambrica directa asume ca[r]acter politico de seria importancia y es natural que asuntos de tal naturaleza no pueda[n] ventilarse sino por conductos absolutamente oficiales responsables y reservados caracteres que es imposible pueda reunir como co[m]isionado el sr na[w]ashima el sr nawas[h]ima es en japon de modestisimo nivel social no es como se dice entre nos[o]tros ni mucho menos de cuerpo imperial alguno se le conoce en ciertos circulos por haber prestado sus [s]ervicios con los sres vargas cirlos y frago como inte[r]prete segundo actualmente no e[x]iste en japon estacion inhalambrica que tenga potencia bastante para pon[e]rse en comunicacion directa con nuestro pais la de mayor al[c]ance esta solo ordinariamente en comunicacion con honululu [s]e que existe un proyect[o] para instalar en la costa norte del pais una estacion inhalambrica con una potencia que le permitira ponerse en comunicacion con el nuestro pero aun no se [h]a pedido siquiera la aprobacion del presupuesto para ello visto lo anterior me permito sugerir a usted que este asunto se trate con la mas grande cautela y exclusivamente por co[n]ductos oficiales",
    "L2_S01": "desde mi arribo a esta capital me he es[t]ado ocupando con el mayor empeno en cumplimentar las comisi[o]nes que tuvo usted a bien [c]onfiarme y espero pronto estar en posibilidad de comunicar a usted favorables resultados con respe[c]to a algun[a]s de ellas acabdo de llegar tuve una entrevista con el director gerente de la compania contratista de la maquinaria que compr[o] el tte corl cirlos quien me informo que la maquinaria qu[e]dari[a] entregada en su totalidad en breve plazo ademas me hizo saber que para salvar las dificultades de orden politico que pudiera[n] presentarse al exportarla la embajada japon[e]sa en washington habia sometido el asunto al gobierno americano poniendolo al t",
    "L2_S02": "[n]to de la clase de maquinaria de qu",
    "L2_S03": "e se trata y que en vista de estas ges[t]iones dicho gobierno no se opondria a que sea embarcada para mexico este procedimiento aun en las actuales circunstancias me parece demasiado singular y muy merecedor de la atencion de nuestro gobierno dias despues de la referida entrevista escribi a la compania contratista haciendole algunas preguntas relativas a la ",
    "L2_S04": "ntrega pago y embar[q]ue de la maquin",
    "L2_S05": "aria con [e]",
    "L2_S06": "fin de confirmar y guardar constancia del hec",
    "L2_S07": "su geren",
    "L2_S08": "te me [h]abia dicho verbalme[nt]",
    "L2_S09": "y en respuesta me manifesto que e[l] sr",
    "L2_S10": "cirlos les [h]abia dado instrucciones de no comunicar a nadie cos alguna relacionada con el contrato u operaciones celebradas con el adjunto me permito remitir a usted copia destos dos documentos para que usted mismo [pu]eda justipreciar sus fines como ademas de esto y no obstante las instruciones que usted se sir[v]io darle el sr cirlos se esfuerza porque sta legacion tenga el menor conocimiento posible de sus pasos me ha parecido prudente para no entorpecer por manera algun[a] sus gestiones abstenerme en lo posible de tomar participio en los asuntos que [el] trate sin dejar por esto naturalmente de prestarle toda la ayuda que de mi haya menester y de vigilar cuidadoso de nuestros in[t]ereses parece que el sr cirlos desea regresar a me[x]ico cuanto antes nada me ha dicho con respecto al mecanico o [solano] [y] [el] [interprete] [nawash]ima que estan a[q]ui comisionados con el pero creo que a menos que us[t]ed lo disponga de otra manera seria conveniente regresaran a mexico tan [l]uego como se embarque la maquinaria que estan recibiendo en caso de que no puedan irse en el barco en que se remita esta sup[o]ngo que el [s]r de negri [h]abra estado ya en esa ca",
    "L2_S11": "[a]pital y dado a usted",
    "L2_S12": "cuenta de algunos in[c]identes relacionados con [l]a persona de quien me vengo ocupando y me permito rogarle los tenga presentes al formar concepto de los asuntos en que esta legacion o yo en lo personal hay[a]n tenido intervencion"
}


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip()] = parts[1].strip()
    return mp


def mechanical():
    mp = load_key()
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        sid, ph_s, ct = ln.split("\t", 2)
        ph = int(ph_s)
        pairs = []
        for i, ch in enumerate(ct.strip()):
            unit = f"K{((i + ph) % 5) + 1}:{ch}"
            pairs.append((unit, mp.get(unit, None)))
        yield sid.strip(), [pairs]


def reading():
    return dict(READINGS)


if __name__ == "__main__":
    n_tot, n_map = 0, 0
    for _, runs in mechanical():
        for pairs in runs:
            for _, p in pairs:
                n_tot += 1
                if p is not None:
                    n_map += 1
    print(f"Replayed {n_tot} cipher letters ({n_map} mapped, {n_tot - n_map} unmapped).")
