from pyswip import Prolog

def consultar_prolog(sintomas):
    prolog = Prolog()
    prolog.consult("diagnostico.pl")

    if len(sintomas) == 1:
        return "Sintoma não identificado. Tente adicionar mais sintomas."

    sintomas_query = ", ".join(sintomas)
    query = f"diagnostico([{sintomas_query}], Doenca)"
    result = list(prolog.query(query))

    if result:
        doenca = result[0]['Doenca']
        return f"Possível diagnóstico: {doenca.capitalize()}"
    else:
        return "Nenhum diagnóstico encontrado. Tente outra combinação de sintomas."
