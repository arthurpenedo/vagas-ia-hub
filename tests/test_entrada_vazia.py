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


def test_email_valido_com_tipo_errado_devolve_false():
    from hub import newsletter

    assert newsletter._email_valido(None) is False
    assert newsletter._email_valido(5) is False


def test_urls_do_sitemap_sem_texto_devolve_lista_vazia():
    assert coleta.urls_do_sitemap(None, r"/jobs/") == []
