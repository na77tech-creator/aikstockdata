PYTHON ?= python3
BASH ?= bash
NODE ?= node

.PHONY: help syntax validate mcp-smoke links curl watch

help:
	@echo "Available targets:"
	@echo "  make syntax     - Check syntax of Python, shell, and MJS scripts"
	@echo "  make validate   - Run scripts/validate_public_data.py"
	@echo "  make mcp-smoke  - Run examples/mcp_client_smoke.py"
	@echo "  make links      - Run scripts/check_doc_links.py"
	@echo "  make curl       - Run examples/curl_recipes.sh"
	@echo "  make watch      - Run examples/disclosures_watch.py"

syntax:
	@for f in examples/quickstart.py examples/disclosures_watch.py examples/mcp_client_smoke.py examples/pandas_quickstart.py scripts/validate_public_data.py scripts/check_doc_links.py; do \
		if [ -f "$$f" ]; then \
			echo "[py_compile] $$f"; \
			$(PYTHON) -m py_compile "$$f" || exit 1; \
		fi; \
	done
	@if [ -f examples/curl_recipes.sh ]; then \
		echo "[bash -n] examples/curl_recipes.sh"; \
		$(BASH) -n examples/curl_recipes.sh || exit 1; \
	fi
	@if [ -f examples/fetch_stock_safe.mjs ] && command -v $(NODE) >/dev/null 2>&1; then \
		echo "[node --check] examples/fetch_stock_safe.mjs"; \
		$(NODE) --check examples/fetch_stock_safe.mjs || exit 1; \
	fi

validate:
	$(PYTHON) scripts/validate_public_data.py

mcp-smoke:
	$(PYTHON) examples/mcp_client_smoke.py

links:
	$(PYTHON) scripts/check_doc_links.py

curl:
	$(BASH) examples/curl_recipes.sh

watch:
	$(PYTHON) examples/disclosures_watch.py
