.PHONY: site test lint

DPS_APP ?= $(firstword $(wildcard ../../development/python/discord-profile-studio ../discord-profile-studio))
DPS_ADDONS ?= $(firstword $(wildcard ../../development/python/discord-profile-studio-addons ../discord-profile-studio-addons))
PY = uv run -q --isolated --no-project --with "$(DPS_APP)[dev]"

define check_app
	@test -d "$(DPS_APP)/src/discord_profile_studio" || { echo "Discord Profile Studio repository not found; set DPS_APP or clone it to ../discord-profile-studio." >&2; exit 1; }
endef

site:
	$(check_app)
	DPS_APP="$(DPS_APP)" DPS_ADDONS="$(DPS_ADDONS)" PYTHONPATH="$(DPS_APP)/src" $(PY) python tools/site.py

test:
	$(check_app)
	test -d dist/site || $(MAKE) site
	DPS_APP="$(DPS_APP)" PYTHONPATH="$(DPS_APP)/src" $(PY) pytest
	node --test tests/extension/card.test.js test/site.test.mjs

lint:
	$(check_app)
	PYTHONPATH="$(DPS_APP)/src" $(PY) ruff check .
	$(PY) ruff format --check .
	PYTHONPATH="$(DPS_APP)/src" $(PY) basedpyright
	npx --yes prettier@3.9.6 --check .
