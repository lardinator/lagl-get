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


class TestParseOcrProse:
    def setup_method(self):
        self.parser = ProtParser()

    def test_pattern_a_explicit_counts(self):
        text = """
        Vid omröstning genom omröstningsapparat.
        Ja: 234   Nej: 57   Avstår: 7
        """
        result = self.parser._parse_ocr_prose(text)
        assert result is not None
        assert result.ja == 234
        assert result.nej == 57
        assert result.avstar == 7
        assert result.metod == "omröstning"

    def test_pattern_b_prose_sentence(self):
        text = "Utskottets hemställan bifölls med 151 röster mot 149 för reservationen."
        result = self.parser._parse_ocr_prose(text)
        assert result is not None
        assert result.ja == 151
        assert result.nej == 149
        assert result.avstar is None
        assert result.metod == "omröstning"

    def test_acclamation_no_numbers(self):
        text = "Utskottets hemställan bifölls."
        result = self.parser._parse_ocr_prose(text)
        assert result is not None
        assert result.metod == "acklamation"
        assert result.ja is None
        assert result.nej is None

    def test_ocr_noise_ja_with_space(self):
        # OCR sometimes splits "Ja" as "J a"
        text = "J a: 200  N ej: 30  Avstår: 5"
        result = self.parser._parse_ocr_prose(text)
        assert result is not None
        assert result.ja == 200
        assert result.nej == 30

    def test_no_voting_returns_none(self):
        text = "Riksdagen behandlade frågan om statsbudgeten."
        result = self.parser._parse_ocr_prose(text)
        assert result is None

    def test_partier_empty_for_era1(self):
        text = "Ja: 100  Nej: 50  Avstår: 0"
        result = self.parser._parse_ocr_prose(text)
        assert result.partier == {}

    def test_pattern_a_dotall_noise_between_tokens(self):
        # Noise between vote counts forces DOTALL path
        text = "Ja: 100\n[oläsligt text]\nNej: 50\n*\nAvstar: 5"
        result = self.parser._parse_ocr_prose(text)
        assert result is not None
        assert result.ja == 100
        assert result.nej == 50

    def test_acclamation_rejected_when_digits_present(self):
        # Corrupt text: "bifölls" with numbers but no "med" — should return None, not acklamation
        text = "bifölls 151 röster mot 149"
        result = self.parser._parse_ocr_prose(text)
        # Pattern B fails (no "med"), acklamation must NOT fire because digits present
        assert result is None

    def test_none_input_returns_none(self):
        assert self.parser._parse_ocr_prose(None) is None

    def test_empty_string_returns_none(self):
        assert self.parser._parse_ocr_prose("") is None
