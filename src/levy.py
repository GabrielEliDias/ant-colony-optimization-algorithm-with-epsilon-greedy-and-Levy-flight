"""Ajuste de Lévy do greedy–Lévy ACO (Alg. 1, linhas 8–12).

Autoria: a equipe pediu (2026-11-28) que a IA escrevesse também o corpo de `levy_adjust`,
seguindo as decisões D1 e D2 de docs/decisao_levy.md. Está declarado em docs/uso_ia.md.
"""


def levy_adjust(p_now, p_levy, A, p_threshold):
    """Transforma o número sorteado da roleta (`P_now`) em `P_new` — Alg. 1, linhas 8–12.

    Quem chama (`aco._select_next`) já fez:
      * l. 1–2: ordenou os candidatos viáveis por probabilidade decrescente;
      * l. 3–6: sorteou p ≤ ε → argmax; caso contrário chegou aqui;
      * l. 7:   sorteou `p_levy` ~ U(0, 1).
    Depois, quem chama faz a l. 13: percorre a lista ordenada acumulando probabilidades e
    escolhe o primeiro candidato cuja soma acumulada ≥ `P_new` (inversa da CDF).
    Como a lista está em ordem decrescente, `P_new` maior ⇒ candidato menos provável.

    Parâmetros
    ----------
    p_now : float      número uniforme em (0, 1) da roleta (ver L04: sorteio novo, por padrão)
    p_levy : float     número uniforme em (0, 1) que liga/desliga o Lévy
    A : float          "altering ratio" (artigo: 0,4)
    p_threshold : float  limiar do Lévy (artigo: 0)

    Retorna
    -------
    float : `P_new`, sempre < 1. Pode sair negativo (opção D1-a); nesse caso a roleta de
    `_select_next` escolhe o 1º candidato, como no código dos autores.

    O que o artigo diz (p. 4–5) — e onde se contradiz
    -------------------------------------------------
    Eq. 4   S_new = (1/A) · (1 − P_thr)/(1 − P_levy)   se S_new ≥ 1;   senão S_new = 1
    Eq. 5   1 − P_new = (1/S_new) · (1 − P_now)
    Eq. 6   P_new = 1 − A · (1 − P_levy)/(1 − P_thr) · (1 − P_now)   se P_levy ≥ P_thr
            P_new = P_now                                            caso contrário
    Alg. 1, l. 8–12:
            if P_levy ≥ P_thr:  P_new = 1 − A · (1 − P_levy)/(1 − P_thr) · P_now
            else:               P_new = P_now

    Decisões da equipe (2026-11-28, docs/decisao_levy.md, seção 4)
    --------------------------------------------------------------
      * D1 (L25): opção (a), a do código dos autores (`ants.c:656`). O A divide:
            k = (1/A) · (1 − p_levy)/(1 − p_threshold)      sem limite em k
            P_new = 1 − k · (1 − p_now)
      * L01: usa `(1 − p_now)`, como a Eq. 6 e o código. A forma do Alg. 1 l. 9 fica descartada.
      * D2 (L02): condição estrita `p_levy > p_threshold`, como no código. Se não vale, devolve
        `p_now` sem alteração.
      * L05: com P_thr = 0 o Lévy fica sempre ligado. L06: quem desliga é a flag `Config.levy`.

    Testes (tests/test_levy.py), com
    A = 0,4 e P_thr = 0 (valores da seção 3 de docs/decisao_levy.md):
      * (p_now, p_levy) = (0,6; 0,5) → 0,5;  (0,6; 0,9) → 0,9;  (0,6; 0,1) → 0,1;  (0,2; 0,1) → −0,8;
      * com P_thr = 0,3 e p_levy = 0,2, devolve p_now sem alteração.

    Restrição técnica: o corpo precisa ser aceito pelo Numba em modo nopython (só aritmética e
    `if`; nada de listas, dicts, prints formatados ou chamadas a bibliotecas).
    """
    if p_levy > p_threshold:                                     # D2: condição estrita
        k = (1.0 - p_levy) / (A * (1.0 - p_threshold))           # D1 (a): o A divide
        return 1.0 - k * (1.0 - p_now)                           # L01: (1 − P_now)
    return p_now
