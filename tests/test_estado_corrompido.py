import json

import pytest

from hub import newsletter


def test_ler_estado_corrompido_avisa_e_nao_apaga(tmp_path, monkeypatch):
    arq = tmp_path / "estado.json"
    arq.write_text('{"ultimoEnvio": "2026-12-1', encoding="utf-8")  # cortado no meio
    monkeypatch.setattr(newsletter, "ESTADO", arq)
    with pytest.raises(ValueError, match="estado.json"):
        newsletter.ler_estado()
    assert arq.read_text(encoding="utf-8").startswith('{"ultimoEnvio"')  # não zerou: reenviaria e-mail


def test_ler_estado_que_nao_e_objeto(tmp_path, monkeypatch):
    arq = tmp_path / "estado.json"
    arq.write_text("[1, 2]", encoding="utf-8")
    monkeypatch.setattr(newsletter, "ESTADO", arq)
    with pytest.raises(TypeError, match="objeto"):
        newsletter.ler_estado()


def test_ler_estado_com_bom(tmp_path, monkeypatch):
    arq = tmp_path / "estado.json"
    arq.write_bytes(b"\xef\xbb\xbf" + b'{"ultimoEnvio": "2026-12-17"}')
    monkeypatch.setattr(newsletter, "ESTADO", arq)
    assert newsletter.ler_estado() == {"ultimoEnvio": "2026-12-17"}


def test_rodar_com_estado_corrompido_devolve_mensagem(tmp_path, monkeypatch):
    (tmp_path / "v.json").write_text(json.dumps({"vagas": []}), encoding="utf-8")
    (tmp_path / "i.json").write_text("{}", encoding="utf-8")
    (tmp_path / "e.json").write_text("{quebrado", encoding="utf-8")
    (tmp_path / "c.json").write_text(json.dumps({"endpoint": "https://x", "chave": "k"}), encoding="utf-8")
    for nome, arq in (("VAGAS", "v"), ("INDIC", "i"), ("ESTADO", "e"), ("CONFIG", "c")):
        monkeypatch.setattr(newsletter, nome, tmp_path / f"{arq}.json")
    assert "não é um JSON válido" in newsletter.rodar()
