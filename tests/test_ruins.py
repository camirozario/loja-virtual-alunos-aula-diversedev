"""
Testes "que não testam": exercício da Aula 05.

Todos passam. Prove, alterando o código para uma versão errada,
que eles não protegem nada. Depois, reescreva cada um.
"""

import pytest

from carrinho import Carrinho
from descontos.cupom import aplica_cupom
from frete import calcula_frete, PesoInvalido


# ==================================================
# TESTE 01 — Aplicação de cupom
# ==================================================

# TESTE RUIM
# O teste não valida o resultado esperado, pois compara
# o retorno da função com o retorno da própria função.
# Mesmo que a função retorne um valor incorreto, o teste passa.

def test_aplica_cupom():
    resultado = aplica_cupom(100, "PROMO10")
    assert resultado == aplica_cupom(100, "PROMO10")


# TESTE CORRIGIDO
# Uma solução é utilizar um valor esperado conhecido
# para comparar com o resultado da função.

def test_aplica_cupom_corrigido():
    resultado = aplica_cupom(100, "PROMO10")
    assert resultado == 90


# ==================================================
# TESTE 02 — Cupom inválido
# ==================================================

# TESTE RUIM
# O teste não verifica se ocorreu a exceção esperada.
# Independentemente de a função lançar ou não uma exceção,
# o teste passa.
#
# Exception é uma classe genérica que captura a maioria
# das exceções comuns do Python.
#
# O pass indica que nenhuma ação será executada quando
# uma exceção for capturada.

def test_cupom_invalido():
    try:
        aplica_cupom(100, "XYZ")
    except Exception:
        pass


# ==================================================
# TESTE 03 — Cálculo de frete
# ==================================================

# TESTE RUIM
# Qualquer valor diferente de None faria o teste passar,
# inclusive um valor de frete incorreto ou negativo.

def test_frete():
    assert calcula_frete(total=200, peso=3) is not None


# TESTE CORRIGIDO
# Verifica se o frete é realmente gratuito para uma compra
# cujo valor ultrapassa o limite de frete grátis.

def test_frete_corrigido():
    assert calcula_frete(total=200, peso=3) == 0


# TESTE COMPLEMENTAR — Peso negativo
# O pytest.raises() verifica se a função lança uma
# exceção específica quando é executada.
#
# Neste caso, esperamos que um peso negativo provoque
# a exceção PesoInvalido.

def test_frete_peso_negativo():
    with pytest.raises(PesoInvalido):
        calcula_frete(total=200, peso=-3)


# ==================================================
# TESTE 04 — Total do carrinho
# ==================================================

# TESTE RUIM
# O teste compara o retorno do método com ele mesmo,
# sem verificar se o valor calculado está correto.

def test_total_carrinho():
    c = Carrinho()
    c.adicionar("caneca", preco=30.0, quantidade=2)
    assert c.total() == c.total()


# TESTE CORRIGIDO
# Compara o total calculado com o valor esperado,
# considerando o preço unitário e a quantidade.

def test_total_carrinho_corrigido():
    c = Carrinho()
    c.adicionar("caneca", preco=30.0, quantidade=2)
    assert c.total() == 60.0