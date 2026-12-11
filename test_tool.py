# Created and owned by Shoukhin.
import unittest
from tool import simulate
def f(i,packets,w=1):return dict(id=i,weight=w,packets=packets)
class Tests(unittest.TestCase):
    def test_round_order(self):
        r=simulate(100,[f("a",[100,100]),f("b",[100,100])])
        self.assertEqual([(x["round"],x["flow"]) for x in r["trace"]],[(1,"a"),(1,"b"),(2,"a"),(2,"b")])
    def test_weight(self):
        r=simulate(100,[f("a",[100,100]),f("b",[100,100],2)])
        self.assertEqual([x["flow"] for x in r["trace"]],["a","b","b","a"])
    def test_credit(self):
        r=simulate(100,[f("a",[150,50])])
        self.assertEqual([x["round"] for x in r["trace"]],[2,2])
    def test_skip(self):
        r=simulate(1,[f("a",[10**9])])
        self.assertEqual(r["rounds"],10**9)
        self.assertEqual(r["trace"][0]["round"],10**9)
    def test_conservation(self):
        flows=[f("a",[123,7,302,20]),f("b",[40,50,100],3),f("c",[])]
        r=simulate(11,flows)
        self.assertEqual(r["packets"],7)
        for a,b in zip(flows,r["flows"]):
            self.assertEqual(a["packets"],[x["bytes"] for x in r["trace"] if x["flow"]==a["id"]])
            self.assertEqual(sum(a["packets"]),b["sent_bytes"])
    def test_reference(self):
        # Compare skipped rounds with a simple independent loop.
        flows=[f("a",[31,13,8]),f("b",[25,40],2)]
        queues=[list(x["packets"]) for x in flows];credits=[0,0];rounds=0;trace=[]
        while any(queues):
            rounds+=1
            for i,q in enumerate(queues):
                if not q:continue
                credits[i]+=3*flows[i]["weight"]
                while q and credits[i]>=q[0]:
                    size=q.pop(0);credits[i]-=size
                    trace.append({"round":rounds,"flow":flows[i]["id"],"bytes":size})
        self.assertEqual(simulate(3,flows)["trace"],trace)
    def test_empty(self):
        self.assertEqual(simulate(1,[f("a",[])])["rounds"],0)
    def test_invalid(self):
        for q,flows in ((0,[]),(1,[f("a",[0])]),(1,[f("a",[True])]),(1,[f("a",[]),f("a",[])]),(1,[f("a",[],0)]),(1,None)):
            with self.assertRaises(ValueError):simulate(q,flows)
