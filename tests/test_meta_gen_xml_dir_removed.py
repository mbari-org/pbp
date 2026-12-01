"""Tests for #136: the deprecated --xml-dir option is removed entirely."""

import pytest

from pbp.hmb_plot.main_plot import parse_arguments


BASE_ARGV = [
    "pbp",
    "--recorder", "sm3",
    "--start", "2020-01-01",
    "--end", "2020-01-02",
    "--prefix", "MARS_",
]


def test_xml_dir_option_is_gone(monkeypatch):
    monkeypatch.setattr(
        "sys.argv", BASE_ARGV + ["--xml-dir", "some/dir"]
    )
    with pytest.raises(SystemExit):
        parse_arguments()


def test_parsed_args_has_no_xml_dir(monkeypatch):
    monkeypatch.setattr("sys.argv", list(BASE_ARGV))
    opts = parse_arguments()
    assert not hasattr(opts, "xml_dir")


def test_core_options_still_parse(monkeypatch):
    monkeypatch.setattr("sys.argv", list(BASE_ARGV))
    opts = parse_arguments()
    assert opts.recorder == "sm3"
    assert opts.prefix == ["MARS_"]