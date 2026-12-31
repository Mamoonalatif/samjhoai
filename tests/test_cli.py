from samjhoai.cli import main


def test_chat_ends_quietly_when_input_closes(monkeypatch, capsys):
    def closed(prompt):
        raise EOFError

    monkeypatch.setattr("builtins.input", closed)
    main(["chat"])
    assert "Synthetic shop" in capsys.readouterr().out
