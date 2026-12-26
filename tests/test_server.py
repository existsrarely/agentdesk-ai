import unittest,sys
sys.path.insert(0,".")
from server import run_workflow,load_config
class T(unittest.TestCase):
 def test_run(self): self.assertEqual(len(run_workflow("gym",["planner","hooks"])),2)
 def test_empty_text(self): self.assertTrue(run_workflow("",["planner"])[0]["output"])
 def test_unknown(self):
  with self.assertRaises(ValueError): run_workflow("x",["nope"])
 def test_config_respected(self): self.assertEqual(load_config()["app_name"],"AgentDesk AI")
if __name__=="__main__": unittest.main()
