# Demo project only for potential pytest-bdd issue

Ref https://github.com/pytest-dev/pytest-bdd/issues/802

With python 3.13, I'm getting many warnings for tests.
This bare-bones project illustrates the problem.

This project contains a single feature file, and some dummy
step definitions that do nothing.  A warning is raised for
each scenario in the feature file.

## Setup

Create venv with python 3.13, install dependencies in there.

```
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running

```
pytest
```

This runs the features, which produces the following:

```
$ pytest
====================================== test session starts ======================================
platform darwin -- Python 3.13.1, pytest-9.0.2, pluggy-1.6.0
rootdir: /Users/jeff/Documents/Projects/pytest-bdd-fixture-warning
plugins: bdd-7.3.0
collected 2 items

test_dog.py ..                                                                            [100%]

======================================= warnings summary ========================================
.venv/lib/python3.13/site-packages/pytest_bdd/scenario.py:268
  .venv/lib/python3.13/site-packages/pytest_bdd/scenario.py:268: PytestWarning: usefixtures() in test_dog.py::test_patting_the_dog without arguments has no effect
    @pytest.mark.usefixtures(*func_args)

.venv/lib/python3.13/site-packages/pytest_bdd/scenario.py:268
  .venv/lib/python3.13/site-packages/pytest_bdd/scenario.py:268: PytestWarning: usefixtures() in test_dog.py::test_feeding_the_dog without arguments has no effect
    @pytest.mark.usefixtures(*func_args)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================================= 2 passed, 2 warnings in 0.01s =================================
```

I can suppress these warnings with a .pytest.ini file like this:

```
filterwarnings =
    ignore:.*usefixtures\(\).*has no effect:pytest.PytestWarning
```

but that's not clear from current docs for newbies like me.