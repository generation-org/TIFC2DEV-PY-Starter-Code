# TIFC2DEV-PY-EQ-05: Testing Lab Starter

This project contains a small Flask Helpdesk API and a focused pytest lab.

## Setup

```bash
cd backend
python -m pip install -r requirements.txt
python -m pytest tests/test_ticket_quality.py -v
```

## Expected starting result

The supplied starter test file contains one completed reference test. You should see:

```text
1 passed
```

The update-route defects are not exposed until you write the required tests.

## Learner scope

You may modify:

- `app/routes/ticket_routes.py`
- `tests/test_ticket_quality.py`

Do not modify:

- `tests/conftest.py`
- the fixtures simply to make tests pass

Follow the learner handout and use the Reproduce, Locate, Understand, Fix, Verify protocol.
