from pathlib import Path

from wcbb import config


def test_data_dir_is_honored_and_defaults_outside_the_repo(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "REPO", tmp_path)
    monkeypatch.delenv("WCBB_DATA_DIR", raising=False)
    assert config.load_config().data_dir == Path("/home/ubuntu/wcbb-data")
    (tmp_path / ".env").write_text("WCBB_DATA_DIR=/srv/x\n")
    cfg = config.load_config()
    assert cfg.raw_dir == Path("/srv/x/raw/odds") and cfg.state_dir == Path("/srv/x/state")
