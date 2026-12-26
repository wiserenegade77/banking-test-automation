# Banking-test-automation

API tests in Python, Pytest and requests. They currently run against a public practice API. A mock bank service is being built in 'app/' and will replace it.

## Run it

You need Python 3.12 or newer.

    git clone https://www.github.com/wiserenegade77/banking-test-automation.git
    cd banking-test-automation
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env           # Windows: copy .env.example .env
    pytest

you should see '8 passed'.

## Prove the tests can fail

'tools/broken-server.py' answers every request with an error, so every test must fail against it.

    python tools/broken-server.py       # First Terminal
    pytest                              # Second Terminal
