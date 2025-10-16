% Sintomas comuns
sintoma(febre).
sintoma(dor_de_cabeca).
sintoma(cansaco).
sintoma(tosse).
sintoma(dor_de_garganta).
sintoma(resfriado).

% Doenças com seus sintomas
doenca(gripe, [febre, tosse, dor_de_garganta]).
doenca(resfriado, [febre, dor_de_garganta]).
doenca(covid, [febre, tosse, dor_de_garganta, cansaco]).
doenca(alergia, [dor_de_garganta, tosse]).
doenca(estresse, [dor_de_cabeca, cansaco]).
doenca(sinusite, [resfriado, dor_de_garganta, tosse, dor_de_cabeca]). 

% Diagnóstico baseado em sintomas
diagnostico(Sintomas, Doenca) :-
    doenca(Doenca, ListaSintomas),
    subset(Sintomas, ListaSintomas),
    length(Sintomas, Len),
    length(ListaSintomas, Len).
