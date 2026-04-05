*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}          https://example.com
${SEARCH_BOX}   id=searchInput
${SEARCH_TERM}  Robot Framework
${RESULT_ID}    id=resultStats

*** Test Cases ***
Search And Verify Element
    Open Browser    ${URL}    Chrome
    Maximize Browser Window
    Wait Until Element Is Visible    ${SEARCH_BOX}    timeout=10
    Input Text    ${SEARCH_BOX}    ${SEARCH_TERM}
    Press Keys    ${SEARCH_BOX}    RETURN
    Wait Until Element Is Visible    ${RESULT_ID}    timeout=10
    Element Should Be Visible    ${RESULT_ID}
    [Teardown]    Close Browser