"""Keep portable delivery records complete and repository adoption consistent."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DeliveryNarrativeTests(unittest.TestCase):
    """Guard the reusable record fields and their adopted entry points."""

    def test_repository_pr_template_matches_portable_source(self):
        self.assertEqual(
            (ROOT / '.github/pull_request_template.md').read_text(),
            (ROOT / 'skills/github-manager/assets/pull-request.template.md').read_text())

    def test_portable_records_cover_outcomes_checks_and_limits(self):
        requirements = {
            'skills/github-manager/assets/commit-message.template.txt':
                ['Why:', 'Change:', 'Safeguards:', 'Validation:', 'Limits:', 'Refs #'],
            'skills/github-manager/assets/pull-request.template.md':
                ['Outcome and rationale', 'Features:', 'Fixes:', 'Remediation:',
                 'Candidate:', 'Checks:', 'Review:', 'Limits:', 'otherwise Refs'],
            'skills/release-manager/assets/release-notes.template.md':
                ['Highlights:', 'Features:', 'Fixes:', 'Remediation:', 'Validation:',
                 'Closed tickets:', 'Open tickets:', 'Publication receipt:'],
        }
        for name, fields in requirements.items():
            text = (ROOT / name).read_text()
            for field in fields:
                with self.subTest(name=name, field=field):
                    self.assertEqual(text.count(field), 1)

    def test_relevant_roles_route_to_shared_contract(self):
        for role in ['github-manager', 'release-manager', 'wrap-it-up']:
            with self.subTest(role=role):
                self.assertIn('DELIVERY-RECORDS.md#commit-pr-and-release-narrative',
                              (ROOT / 'skills' / role / 'SKILL.md').read_text())


if __name__ == '__main__':
    unittest.main()
