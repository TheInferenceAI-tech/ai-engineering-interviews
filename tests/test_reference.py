import json
from pathlib import Path
import unittest
import check
import reference

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'curriculum.json').read_text())

class PublicContracts(unittest.TestCase):
    pass

def make_case(lesson, case):
    def test(self):
        failures = check.evaluate(getattr(reference, lesson['function']), [case])
        self.assertEqual(failures, [], '\n'.join(failures))
    return test

for lesson in MANIFEST['lessons']:
    for item in json.loads((ROOT / lesson['cases']).read_text()):
        setattr(PublicContracts, 'test_' + lesson['id'] + '_' + item['name'], make_case(lesson, item))

class CheckerIntegrity(unittest.TestCase):
    def test_wrong_implementation_is_rejected(self):
        first = MANIFEST['lessons'][0]
        cases = json.loads((ROOT / first['cases']).read_text())
        self.assertTrue(check.evaluate(lambda *args: None, [cases[0]]))

    def test_starter_is_a_visible_todo(self):
        for lesson in MANIFEST['lessons']:
            starter = check.load(ROOT / lesson['exercise'])
            first = json.loads((ROOT / lesson['cases']).read_text())[0]
            failures = check.evaluate(getattr(starter, lesson['function']), [first])
            self.assertTrue(failures)
            self.assertIn('TODO', failures[0])

    def test_unexpected_error_is_a_failure(self):
        def broken(*args):
            raise RuntimeError('synthetic implementation failure')
        self.assertTrue(check.evaluate(broken,[{'name':'unexpected','args':[],'expected':0}]))

    def test_error_contract_is_required(self):
        self.assertTrue(check.evaluate(lambda *args:0,[{'name':'must_reject','args':[],'raises':'ValueError'}]))

    def test_recursive_comparison_rejects_bad_shapes(self):
        self.assertFalse(check.same({'x':[1]}, {'x':[1,2]}))
        self.assertFalse(check.same(True, 1))
        self.assertFalse(check.same(float('nan'), 0))
        self.assertFalse(check.same({'extra':1}, {}))

class DecisionProperties(unittest.TestCase):
    def test_capacity_respects_target(self):
        for rate in [0,.5,1,7,30]:
            plan = reference.capacity_plan(rate,.2,.65)
            if plan['replicas']:
                self.assertLessEqual(plan['offered_load']/plan['replicas'],.65)

    def test_break_even_satisfies_mixture(self):
        for baseline in [1,2,3,4,5]:
            fraction = reference.cache_break_even(1,5,baseline)
            self.assertLessEqual(fraction*1+(1-fraction)*5,baseline+1e-12)

    def test_total_variation_symmetry(self):
        p,q=[.2,.3,.5],[.1,.7,.2]
        self.assertAlmostEqual(reference.total_variation(p,q),reference.total_variation(q,p))
        self.assertAlmostEqual(reference.total_variation(p,p),0)

    def test_paired_conservation(self):
        result = reference.paired_delta([0,1,2,3],[1,1,0,4])
        self.assertEqual(result['wins']+result['ties']+result['losses'],4)
