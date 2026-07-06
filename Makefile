.PHONY: install init-db run test test-visible test-hidden clean docker-test

install:
	pip install -r requirements.txt

init-db:
	python scripts/init_db.py

run:
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

test-visible:
	pytest -q tests/visible

test-hidden:
	pytest -q tests/hidden

test:
	pytest -q tests

docker-test:
	docker compose build
	docker compose run --rm app make test

clean:
	rm -rf .pytest_cache __pycache__ app/__pycache__ app/*/__pycache__ tests/*/__pycache__
	rm -f *.sqlite3 *.db
