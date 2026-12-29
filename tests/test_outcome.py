"""Exercise the OUT-001 policy boundary."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts.validate_delivery import Gate


class OutcomeTest(unittest.TestCase):
    def test_opt_in(self):
        policy = json.loads((Path(__file__).resolve().parents[1] / '.delivery.json').read_text())
        plan = policy.pop('outcome')
        exempt = dict(mode='none', owner='Lead', reason='Whitespace change')
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'policy.json'

            def accepts(data):
                path.write_text(json.dumps(data))
                return Gate(Path(tmp)).policy(path.name) is not None

            self.assertTrue(accepts(policy))
            for item in [plan, dict(plan, baseline='0/20'), exempt]:
                self.assertTrue(accepts(dict(policy, outcome=item)))
            invalid = [None, {}, dict(exempt, reason=' '), dict(exempt, metric='x'),
                       dict(plan, decision_date='2027-02-29'), dict(plan, guardrails=[]),
                       dict(plan, guardrails=[' ']), dict(plan, source='unknown')]
            invalid.extend({k: v for k, v in plan.items() if k != key} for key in plan)
            invalid.extend({**plan, k: False} for k in plan)
            for item in invalid:
                with self.subTest(item=item):
                    self.assertFalse(accepts(dict(policy, outcome=item)))
