venv:
	@echo "Venv setup (handled by CI)"

api:
	cd compiler/api && python3 compiler.py
	cd compiler/errors && python3 compiler.py
