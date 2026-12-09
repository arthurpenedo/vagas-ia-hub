from hub import classificar, coleta


def test_area_da_vaga_com_none_cai_em_outras():
    assert classificar.area_da_vaga(None) == classificar.OUTRAS
    assert classificar.area_da_vaga(None, None) == classificar.OUTRAS


def test_area_da_vaga_com_titulo_continua_classificando():
    assert classificar.area_da_vaga("Engenheiro de Machine Learning") != classificar.OUTRAS


def test_job_posting_sem_pagina_devolve_none():
    assert coleta.job_posting(None) is None
    assert coleta.job_posting(5) is None
    assert coleta.job_posting("") is None
