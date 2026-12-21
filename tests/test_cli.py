from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_61a21c():
    raw = [" prism ", "quartz\n", "  ", "ledger"]
    assert process_data(raw) == ["prism", "quartz", "ledger"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
