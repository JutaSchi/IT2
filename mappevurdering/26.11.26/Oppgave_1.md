I denne oppgaven skal du lage en funksjon som bygger opp en tekst basert på noen regler. Funksjonen er ikke ferdig skrevet og mangler en
del som bestemmer hvilket dyrenavn som skal legges til. Funksjonen er beskrevet ved hjelp av følgende pseudokode:
FUNCTION beskrivDyr(n):
SET resultat TO " "
FOR hvert tall fra 1 til n
IF i % 2 EQUAL TO 0
SET resultat TO resultat + "Blå "
ELSE
SET resultat TO resultat + "Rød "
ENDIF
// mangler pseudokode her for å legge til dyrenavn
ENDFOR
RETURN resultat
ENDFUNCTION
DISPLAY beskrivDyr(5)

SVAR:

IF i EQUAL TO 3
    SET resultat TO resultat + "Katt "
ELSE IF i EQUAL TO 5
    SET resultat TO resultat + "Hund "
ELSE
    SET resultat TO resultat + "Mus "
ENDIF