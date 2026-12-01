"""Tests for #136: the deprecated --xml-dir option is removed entirely."""

import pytest

from pbp.meta_gen.main_meta_generator_args import parse_arguments


BASE_ARGV = [
    "--recorder", "SOUNDTRAP",
    "--json-base-dir", "/tmp",
    "--output-dir", "/tmp",
    "--uri", "http://example.com",
    "--start", "2020-01-01",
    "--end", "2020-01-02",
    "--prefix", "MARS_",
]


def test_xml_dir_option_is_gone(monkeypatch):
    monkeypatch.setattr("sys.argv", ["pbp meta-gen"] + BASE_ARGV + ["--xml-dir", "some/dir"])
    with pytest.raises(SystemExit):
        parse_arguments()


def test_parsed_args_has_no_xml_dir(monkeypatch):
    monkeypatch.setattr("sys.argv", ["pbp meta-gen"] + BASE_ARGV)
    opts = parse_arguments()
    assert not hasattr(opts, "xml_dir")


def test_core_options_still_parse(monkeypatch):
    monkeypatch.setattr("sys.argv", ["pbp meta-gen"] + BASE_ARGV)
    opts = parse_arguments()
    assert opts.recorder == "SOUNDTRAP"
    assert opts.prefix == ["MARS_"]