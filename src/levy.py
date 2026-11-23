"""Ajuste de Lévy do greedy–Lévy ACO — **escrito pela equipe**.

Este arquivo fica separado de `aco.py` para que a autoria fique explícita na declaração de uso
de IA: a IA gerou só esta docstring e o stub; o corpo de `levy_adjust` é da equipe.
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
    float : `P_new`, que deve ficar em [0, 1).

    O que o artigo diz (p. 4–5) — e onde se contradiz
    -------------------------------------------------
    Eq. 4   S_new = (1/A) · (1 − P_thr)/(1 − P_levy)   se S_new ≥ 1;   senão S_new = 1
    Eq. 5   1 − P_new = (1/S_new) · (1 − P_now)
    Eq. 6   P_new = 1 − A · (1 − P_levy)/(1 − P_thr) · (1 − P_now)   se P_levy ≥ P_thr
            P_new = P_now                                            caso contrário
    Alg. 1, l. 8–12:
            if P_levy ≥ P_thr:  P_new = 1 − A · (1 − P_levy)/(1 − P_thr) · P_now
            else:               P_new = P_now

    Decisões que a equipe precisa tomar (docs/lacunas.md):
      * L01 — `(1 − P_now)` (Eq. 6) ou `P_now` (Alg. 1 l. 9)? Com sorteio novo de P_now, as duas
        têm a mesma distribuição; com `reuse_pnow=True` (L04), não.
      * L02 — condição da Eq. 4 (S_new ≥ 1) ou da Eq. 6 (P_levy ≥ P_thr)? Com A = 0,4 e P_thr = 0
        as duas sempre valem.
      * L05 — com P_thr = 0, a fórmula deixa o Lévy sempre ligado, embora a p. 6 diga que P_thr = 0
        o desliga.
      * L06 — A = 0 dá P_new = 1, não "desligado". No código, "Lévy off" é a flag `Config.levy`.

    Testes que a implementação deve passar (tests/test_levy.py, a escrever pela equipe):
      * resultado em [0, 1) para p_now, p_levy em (0, 1), A = 0,4, P_thr = 0;
      * P_new ≥ P_now (o Lévy só empurra para a cauda) — vale para a Eq. 6 com S_new ≥ 1;
      * P_levy < P_thr ⇒ P_new == P_now.

    Restrição técnica: o corpo precisa ser aceito pelo Numba em modo nopython (só aritmética e
    `if`; nada de listas, dicts, prints formatados ou chamadas a bibliotecas).
    """
    raise NotImplementedError(
        "levy_adjust() é escrita pela equipe — ver docstring e docs/lacunas.md (L01, L02, L05, L06)."
    )
