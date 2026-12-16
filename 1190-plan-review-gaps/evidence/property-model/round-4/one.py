import sys, pytest
sys.exit(pytest.main(["-q", "-p", "no:cacheprovider", "--tb=short", "test_props.py"]))
