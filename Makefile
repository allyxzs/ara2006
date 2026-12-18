.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara2006 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2006 demo
grafico:
	./bin/ara2006 grafico assets/grafico.svg
serve:
	./bin/ara2006 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2006 grafico /tmp/ara2006-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2006-grafico-check.svg
	./bin/ara2006 demo > /dev/null
	./bin/ara2006 fuse exemplo/entrada.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
