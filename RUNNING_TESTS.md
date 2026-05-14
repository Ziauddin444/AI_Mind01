# 🧪 Quick Test Running Guide

**Date**: May 15, 2026  
**Status**: ✅ READY TO RUN

---

## ⚡ Quick Start (3 steps)

### 1️⃣ Install Test Dependencies
```bash
cd /Users/ziauddin/Documents/GitHub/AI_Mind01
pip install pytest pytest-mock pytest-cov
```

### 2️⃣ Run All Tests
```bash
pytest tests/ -v
```

### 3️⃣ View Coverage Report
```bash
pytest tests/ --cov=. --cov-report=html
open htmlcov/index.html
```

---

## 📋 Common Commands

### Run All Tests
```bash
pytest tests/
```

### Run with Verbose Output
```bash
pytest tests/ -v
```

### Run Single Test File
```bash
pytest tests/test_voice.py -v
```

### Run Single Test Class
```bash
pytest tests/test_voice.py::TestSpeak -v
```

### Run Single Test
```bash
pytest tests/test_voice.py::TestSpeak::test_speak_valid_text -v
```

### Generate Coverage Report (Terminal)
```bash
pytest tests/ --cov=. --cov-report=term-missing
```

### Generate Coverage Report (HTML)
```bash
pytest tests/ --cov=. --cov-report=html
# Then open: htmlcov/index.html
```

### Generate Coverage Report (XML)
```bash
pytest tests/ --cov=. --cov-report=xml
# For CI/CD integration
```

### Run Tests with Markers
```bash
# Run only fast tests
pytest tests/ -m fast

# Run only integration tests
pytest tests/ -m integration

# Skip slow tests
pytest tests/ -m "not slow"
```

### Stop on First Failure
```bash
pytest tests/ -x
```

### Show Local Variables on Failure
```bash
pytest tests/ -l
```

### Run Tests in Parallel (if installed)
```bash
# Install: pip install pytest-xdist
pytest tests/ -n auto
```

---

## 📊 Expected Output

### Running All Tests
```
====== test session starts ======
collected 126 items

tests/test_datetime_helpers.py ............ [ 8%]
tests/test_web_utils.py ................ [ 20%]
tests/test_skills.py ......... [ 28%]
tests/test_brain.py ............ [ 40%]
tests/test_voice.py .............. [ 53%]
tests/test_ears.py ........... [ 63%]
tests/test_wake_word.py .............. [ 74%]
tests/test_integration.py ............. [ 85%]
tests/test_error_handling.py ....................... [100%]

====== 126 passed in 8.45s ======
```

### Coverage Report (Terminal)
```
Name                        Stmts   Miss  Cover   Missing
─────────────────────────────────────────────────────────
utils/datetime_helpers.py      45      3    93%    42-44
utils/web_utils.py            65      8    88%    78-82
...
─────────────────────────────────────────────────────────
TOTAL                        768    149    81%
```

---

## 🎯 Test by Module

| File | Command | Tests |
|------|---------|-------|
| **Datetime Utils** | `pytest tests/test_datetime_helpers.py -v` | 13 |
| **Web Utils** | `pytest tests/test_web_utils.py -v` | 15 |
| **Skills** | `pytest tests/test_skills.py -v` | 9 |
| **Brain (LLM)** | `pytest tests/test_brain.py -v` | 16 |
| **Voice** | `pytest tests/test_voice.py -v` | 13 |
| **Ears** | `pytest tests/test_ears.py -v` | 10 |
| **Wake Word** | `pytest tests/test_wake_word.py -v` | 14 |
| **Integration** | `pytest tests/test_integration.py -v` | 15 |
| **Error Handling** | `pytest tests/test_error_handling.py -v` | 21 |

---

## 🔍 Troubleshooting

### Import Errors

**Problem**: `ModuleNotFoundError: No module named 'pytest'`

**Solution**:
```bash
pip install pytest pytest-mock pytest-cov
```

### Missing Dependencies

**Problem**: `ModuleNotFoundError: No module named 'openai'`

**Solution**:
```bash
pip install -r requirements.txt
```

### Test Fails with Mock Error

**Problem**: Mock objects not working

**Solution**: Ensure patches are applied to right module:
```python
@patch('module.where_it_is_used')  # Not where it's defined
def test_something(self, mock_obj):
    pass
```

### Performance Issues

**Problem**: Tests run slowly

**Solution**: Run in parallel:
```bash
pip install pytest-xdist
pytest tests/ -n auto
```

### Can't Import MIND Modules

**Problem**: `No module named 'main'`

**Solution**: Ensure you're in project directory:
```bash
cd /Users/ziauddin/Documents/GitHub/AI_Mind01
pytest tests/ -v
```

---

## 💡 Tips & Tricks

### Create Pytest Config File

Create `pytest.ini`:
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
```

Then run simply:
```bash
pytest
```

### Watch Tests (Auto-run on Change)

```bash
# Install: pip install pytest-watch
ptw tests/
```

### Debug Tests Interactively

```bash
pytest tests/ --pdb
# Opens Python debugger on failure
```

### Generate Test Report

```bash
pytest tests/ --html=report.html --self-contained-html
```

---

## 📊 Coverage Targets

| Module | Target | Method |
|--------|--------|--------|
| **Critical** (brain, skills) | 75%+ | `pytest --cov=brain,skills` |
| **Core** (utils, core) | 80%+ | `pytest --cov=utils,core` |
| **I/O** (voice, ears) | 80%+ | `pytest --cov=voice,ears` |
| **Overall** | 70%+ | `pytest --cov=.` |

---

## 🚀 CI/CD Integration

### GitHub Actions

Add to `.github/workflows/tests.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.9, "3.10", "3.11"]
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
      
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      
      - name: Run tests
        run: |
          pytest tests/ -v --cov=. --cov-report=xml
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
```

---

## 📚 Test Resources

- [Pytest Docs](https://docs.pytest.org/)
- [Pytest Fixtures](https://docs.pytest.org/en/stable/how-to.html#fixtures)
- [Mock Documentation](https://docs.python.org/3/library/unittest.mock.html)
- [Coverage.py](https://coverage.readthedocs.io/)

---

## ✅ Checklist Before Commit

- [ ] Run: `pytest tests/ -v`
- [ ] All tests pass
- [ ] Check coverage: `pytest tests/ --cov=.`
- [ ] Coverage 70%+
- [ ] No warnings in output

---

**Status**: ✅ **READY TO RUN TESTS**

**Next**: Run `pytest tests/ -v` to verify everything works!
