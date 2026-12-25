import unittest

from examples.cite_disclosure import citation


class CitationTests(unittest.TestCase):
    def setUp(self):
        self.finding = {
            "finding": "Revenue *rose*.",
            "section": "MD&A",
            "claim_ids": ["OTHER", "Q_2"],
            "quote": "Sales [net] (年)\n\n> 5% | `estimate`",
            "accession": "001-02",
            "char_offset": 0,
            "quote_source": "claim",
            "quote_claim_id": "Q_2",
        }

    def test_summary_and_multiline_quote_have_distinct_attribution(self):
        self.assertEqual(
            citation("A_B", self.finding),
            r"""**Finding:** Revenue \*rose\*\.

> Sales \[net\] \(年\)
>
> \> 5\% \| \`estimate\`

— A\_B 10-Q, MD\&A, accession 001\-02, character offset 0, source: claim, claim Q\_2""",
        )

    def test_slice_without_quote_claim_does_not_borrow_finding_claims(self):
        self.finding.update(quote_source="sliced_text", quote_claim_id=None,
                            quote="\\*literal*\r\n<script>")
        note = citation("ABC", self.finding)
        self.assertIn(r"> \\\*literal\*" + "\n" + r"> \<script\>", note)
        self.assertTrue(note.endswith(r"source: sliced\_text"))
        self.assertNotIn("OTHER", note)
