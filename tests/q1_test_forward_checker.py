import unittest
from ForwardChainer import ForwardChainer

class TestForwardChecker(unittest.TestCase):
    def test_fc_0(self):
        fc = ForwardChainer("./knowledge_bases/kb_0.json")

        self.assertTrue(fc.fc_entails("p1"))
        self.assertTrue(fc.fc_entails("p2"))
        self.assertTrue(fc.fc_entails("p3"))
        self.assertFalse(fc.fc_entails("something_else"))

    def test_fc_1(self):
        fc = ForwardChainer("./knowledge_bases/kb_1.json")

        self.assertTrue(fc.fc_entails("p1"))
        self.assertTrue(fc.fc_entails("p2"))
        self.assertTrue(fc.fc_entails("p3"))
        self.assertTrue(fc.fc_entails("p4"))
        self.assertTrue(fc.fc_entails("p5"))
        self.assertFalse(fc.fc_entails("something_else"))

    def test_fc_2(self):
        fc = ForwardChainer("./knowledge_bases/kb_2.json")

        self.assertTrue(fc.fc_entails("p1"))
        self.assertTrue(fc.fc_entails("p2"))
        self.assertTrue(fc.fc_entails("p3"))
        self.assertTrue(fc.fc_entails("p4"))
        self.assertTrue(fc.fc_entails("p5"))
        self.assertTrue(fc.fc_entails("p6"))
        self.assertTrue(fc.fc_entails("p7"))
        self.assertFalse(fc.fc_entails("something_else"))
    
    def test_fc_3(self):
        fc = ForwardChainer("./knowledge_bases/kb_3.json")

        self.assertFalse(fc.fc_entails("p1"))
        self.assertFalse(fc.fc_entails("p2"))
        self.assertFalse(fc.fc_entails("p3"))
        self.assertFalse(fc.fc_entails("p4"))
        self.assertFalse(fc.fc_entails("p5"))
        self.assertFalse(fc.fc_entails("p6"))
        self.assertFalse(fc.fc_entails("p7"))
        self.assertFalse(fc.fc_entails("something_else"))

    def test_fc_4(self):
        fc = ForwardChainer("./knowledge_bases/kb_4.json")

        self.assertTrue(fc.fc_entails("p1"))
        self.assertTrue(fc.fc_entails("p2"))
        self.assertTrue(fc.fc_entails("p3"))
        self.assertTrue(fc.fc_entails("p4"))
        self.assertFalse(fc.fc_entails("p5"))
        self.assertFalse(fc.fc_entails("p6"))
        self.assertTrue(fc.fc_entails("p7"))
        self.assertFalse(fc.fc_entails("something_else"))


