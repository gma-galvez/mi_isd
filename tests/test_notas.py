from app.notas import calcular_promedio, aprobar


def test_promedio():
    assert calcular_promedio(8, 9, 7) == 8


def test_aprobado():
    assert aprobar(8) is True


def test_reprobado():
    assert aprobar(5) is False