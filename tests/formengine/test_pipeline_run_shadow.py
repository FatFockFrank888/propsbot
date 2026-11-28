import json

from formengine.pipeline import run_shadow


def test_load_settings_returns_empty_dict_when_missing(tmp_path) -> None:
    assert run_shadow.load_settings(tmp_path / "nope.json") == {}


def test_load_settings_reads_json(tmp_path) -> None:
    path = tmp_path / "settings.json"
    path.write_text(json.dumps({"bankroll": 500}), encoding="utf-8")
    assert run_shadow.load_settings(path) == {"bankroll": 500}


def test_make_ntfy_sender_prints_when_no_topic_configured(capsys) -> None:
    sender = run_shadow.make_ntfy_sender("")
    sender("hej")
    assert "hej" in capsys.readouterr().out


def test_main_passes_parsed_args_to_run(tmp_path, monkeypatch) -> None:
    captured = {}

    def fake_run(settings_path, output_dir):
        captured["settings"] = settings_path
        captured["output"] = output_dir
        return 0

    monkeypatch.setattr(run_shadow, "run", fake_run)
    settings_path = tmp_path / "s.json"
    output_path = tmp_path / "out"
    code = run_shadow.main(["--settings", str(settings_path), "--output", str(output_path)])

    assert code == 0
    assert captured["settings"] == settings_path
    assert captured["output"] == output_path
