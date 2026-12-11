# Created and owned by Shoukhin.
import unittest
from tool import replay
def e(t,a="a",ttl=60,n="service.test"):return dict(at=t,name=n,answer=a,ttl=ttl)
def run(*events):return replay({"events":list(events)})
class Tests(unittest.TestCase):
    def test_hit(self):self.assertEqual(run(e(0),e(30))["hits"],1)
    def test_change(self):
        r=run(e(0),e(30,"b"),e(60,"b"));self.assertEqual(r["mismatches"],1);self.assertEqual(r["events"][2]["answer"],"b")
    def test_zero(self):self.assertEqual(run(e(0,ttl=0),e(0,ttl=0))["hits"],0)
    def test_boundary(self):self.assertEqual(run(e(0),e(60))["hits"],0)
    def test_name_normalization(self):self.assertEqual(run(e(0,n="SERVICE.TEST."),e(1))["hits"],1)
    def test_distinct_names(self):self.assertEqual(run(e(0),e(1,n="other.test"))["hits"],0)
    def test_hit_does_not_refresh(self):
        r=run(e(0),e(59,ttl=100),e(60));self.assertEqual(r["events"][1]["expires_at"],60);self.assertEqual(r["hits"],1)
    def test_empty(self):self.assertEqual(run()["queries"],0)
    def test_invalid(self):
        for item in (e(-1),e(0,ttl=-1),e(0,ttl=True),e(0,n="bad..test"),e(0,n="-bad.test"),e(0,a="")):
            with self.assertRaises(ValueError):run(item)
        with self.assertRaises(ValueError):run(e(2),e(1))
