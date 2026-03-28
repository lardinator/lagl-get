import pytest
from prot_parser import VoteringResult, ProtParser


class TestRmToYear:
    def test_single_year(self):
        assert ProtParser.rm_to_year("1971") == 1971

    def test_single_year_1867(self):
        assert ProtParser.rm_to_year("1867") == 1867

    def test_slash_year(self):
        assert ProtParser.rm_to_year("1975/76") == 1975

    def test_slash_year_modern(self):
        assert ProtParser.rm_to_year("2002/03") == 2002

    def test_slash_year_century_boundary(self):
        assert ProtParser.rm_to_year("1999/00") == 1999

    def test_invalid_returns_0(self):
        assert ProtParser.rm_to_year("okänd") == 0
