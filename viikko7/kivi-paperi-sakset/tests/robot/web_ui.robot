*** Settings ***
Library         SeleniumLibrary
Library         Collections
Library         WebServer.py    ${BASE_URL}
Suite Setup     Start Web Server
Suite Teardown  Stop Web Server
Test Setup      Open Game Page
Test Teardown   Close All Browsers

*** Variables ***
${BASE_URL}     http://127.0.0.1:8000
${BROWSER}      Chrome

*** Test Cases ***
Peli alkaa aloitussivulta
    Page Should Contain    Kivi–paperi–sakset
    Element Should Be Visible    id:pelimuoto
    Element Should Not Be Visible    id:pelialue

Kaksi pelaajaa voi pelata ja pisteet lasketaan
    Select Game Mode    pelaajat
    Element Should Be Visible    id:tokan-siirron-alue
    Click Element    css:#ekan-siirron-valinta button[data-siirto="k"]
    Click Element    css:#tokan-siirron-valinta button[data-siirto="p"]
    Click Button    id:pelaa-kierros
    Wait Until Element Contains    id:eka-siirto    Kivi
    Element Should Contain    id:toka-siirto    Paperi
    Element Should Contain    id:kierroshistoria    Kivi
    Element Should Contain    id:kierroshistoria    Paperi
    Element Should Contain    id:tokan-pisteet    1
    Element Should Contain    id:ekan-pisteet    0

Perus-tekoäly vastaa pelaajan siirtoon
    Select Game Mode    tekoaly
    Element Should Not Be Visible    id:tokan-siirron-alue
    Click Element    css:#ekan-siirron-valinta button[data-siirto="k"]
    Wait Until Element Contains    id:eka-siirto    Kivi
    Assert Valid AI Round
    Element Should Contain    id:kierroshistoria    Kivi

Parannettu tekoäly vastaa pelaajan siirtoon
    Select Game Mode    parempi-tekoaly
    Element Should Not Be Visible    id:tokan-siirron-alue
    Click Element    css:#ekan-siirron-valinta button[data-siirto="k"]
    Wait Until Element Contains    id:eka-siirto    Kivi
    Assert Valid AI Round
    Element Should Contain    id:kierroshistoria    Kivi

Uusi peli nollaa aiemman pistetilanteen
    Select Game Mode    pelaajat
    Click Element    css:#ekan-siirron-valinta button[data-siirto="k"]
    Click Element    css:#tokan-siirron-valinta button[data-siirto="p"]
    Click Button    id:pelaa-kierros
    Wait Until Element Contains    id:tokan-pisteet    1
    Click Button    Aloita uusi peli
    Element Should Contain    id:ekan-pisteet    0
    Element Should Contain    id:tokan-pisteet    0
    Element Should Contain    id:tasapelit    0
    Element Should Contain    id:kierroksen-tulos    Valitse siirto aloittaaksesi.
    ${historian_rivien_maara}=    Get Element Count    css:#kierroshistoria li
    Should Be Equal As Integers    ${historian_rivien_maara}    0

Voittosääntö huomioi vähintään kolmen voiton ja kahden eron
    Select Game Mode    pelaajat
    Play Round And Wait For Score    k    k    0    0    1
    Element Should Be Enabled    css:#ekan-siirron-valinta button[data-siirto="k"]
    Play Round And Wait For Score    k    s    1    0    1
    Element Should Be Enabled    css:#ekan-siirron-valinta button[data-siirto="k"]
    Play Round And Wait For Score    k    s    2    0    1
    Element Should Be Enabled    css:#ekan-siirron-valinta button[data-siirto="k"]
    Play Round And Wait For Score    k    s    3    0    1
    Wait Until Element Contains    id:pelaaja-otsikko    Voittaja: Ensimmäinen pelaaja
    Element Should Contain    id:kierroksen-tulos    Lopputulos: 3–0
    Element Should Be Disabled    css:#ekan-siirron-valinta button[data-siirto="k"]
    Element Should Be Disabled    css:#tokan-siirron-valinta button[data-siirto="s"]
    Start New Game And Wait For Reset
    Element Should Be Enabled    css:#ekan-siirron-valinta button[data-siirto="k"]

    Play Round And Wait For Score    k    s    1    0    0
    Play Round And Wait For Score    s    k    1    1    0
    Element Should Be Enabled    css:#ekan-siirron-valinta button[data-siirto="k"]
    Play Round And Wait For Score    k    s    2    1    0
    Element Should Be Enabled    css:#ekan-siirron-valinta button[data-siirto="k"]
    Play Round And Wait For Score    k    s    3    1    0
    Wait Until Element Contains    id:pelaaja-otsikko    Voittaja: Ensimmäinen pelaaja
    Element Should Contain    id:kierroksen-tulos    Lopputulos: 3–1

    Start New Game And Wait For Reset
    Play Round And Wait For Score    k    s    1    0    0
    Play Round And Wait For Score    s    k    1    1    0
    Play Round And Wait For Score    k    s    2    1    0
    Play Round And Wait For Score    s    k    2    2    0
    Play Round And Wait For Score    k    s    3    2    0
    Element Should Be Enabled    css:#ekan-siirron-valinta button[data-siirto="k"]

    Start New Game And Wait For Reset
    Play Round And Wait For Score    k    s    1    0    0
    Play Round And Wait For Score    s    k    1    1    0
    Play Round And Wait For Score    k    s    2    1    0
    Play Round And Wait For Score    s    k    2    2    0
    Play Round And Wait For Score    k    s    3    2    0
    Play Round And Wait For Score    s    k    3    3    0
    Play Round And Wait For Score    k    s    4    3    0
    Element Should Be Enabled    css:#ekan-siirron-valinta button[data-siirto="k"]

    Start New Game And Wait For Reset
    Play Round And Wait For Score    k    s    1    0    0
    Play Round And Wait For Score    s    k    1    1    0
    Play Round And Wait For Score    k    s    2    1    0
    Play Round And Wait For Score    s    k    2    2    0
    Play Round And Wait For Score    k    s    3    2    0
    Play Round And Wait For Score    s    k    3    3    0
    Play Round And Wait For Score    k    s    4    3    0
    Play Round And Wait For Score    k    s    5    3    0
    Wait Until Element Contains    id:pelaaja-otsikko    Voittaja: Ensimmäinen pelaaja
    Element Should Contain    id:kierroksen-tulos    Lopputulos: 5–3
    Element Should Be Disabled    css:#ekan-siirron-valinta button[data-siirto="k"]
    Element Should Be Disabled    css:#tokan-siirron-valinta button[data-siirto="s"]
    Start New Game And Wait For Reset
    Element Should Be Enabled    css:#ekan-siirron-valinta button[data-siirto="k"]

*** Keywords ***
Open Game Page
    Open Browser    ${BASE_URL}    ${BROWSER}
    Set Selenium Timeout    10 seconds
    Maximize Browser Window

Select Game Mode
    [Arguments]    ${mode}
    Select From List By Value    id:pelimuoto    ${mode}
    Click Button    Aloita uusi peli
    Wait Until Element Is Visible    id:pelialue
    Element Should Contain    id:ekan-pisteet    0
    Element Should Contain    id:tokan-pisteet    0

Assert Valid AI Round
    @{valid_moves}=    Create List    Kivi    Paperi    Sakset
    ${opponent_move}=    Get Text    id:toka-siirto
    List Should Contain Value    ${valid_moves}    ${opponent_move}
    ${score_one}=    Get Text    id:ekan-pisteet
    ${score_two}=    Get Text    id:tokan-pisteet
    ${draws}=    Get Text    id:tasapelit
    ${round_total}=    Evaluate    int($score_one) + int($score_two) + int($draws)
    Should Be Equal As Integers    ${round_total}    1

Play Round And Wait For Score
    [Arguments]    ${first_move}    ${second_move}    ${first_score}    ${second_score}    ${draws}
    Click Element    css:#ekan-siirron-valinta button[data-siirto="${first_move}"]
    Click Element    css:#tokan-siirron-valinta button[data-siirto="${second_move}"]
    Click Button    id:pelaa-kierros
    Wait Until Keyword Succeeds    10 seconds    200 milliseconds    Element Text Should Be    id:ekan-pisteet    ${first_score}
    Wait Until Keyword Succeeds    10 seconds    200 milliseconds    Element Text Should Be    id:tokan-pisteet    ${second_score}
    Wait Until Keyword Succeeds    10 seconds    200 milliseconds    Element Text Should Be    id:tasapelit    ${draws}

Start New Game And Wait For Reset
    Click Button    Aloita uusi peli
    Wait Until Element Contains    id:ekan-pisteet    0
    Wait Until Element Contains    id:tokan-pisteet    0
    Wait Until Element Contains    id:tasapelit    0
    Wait Until Element Contains    id:kierroksen-tulos    Valitse siirto aloittaaksesi.
