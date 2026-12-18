.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1858 demo
grafico:
	./bin/ara1858 grafico assets/grafico.svg
serve:
	./bin/ara1858 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1858 grafico /tmp/ara1858-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1858-grafico-check.svg
	./bin/ara1858 demo > /dev/null
	./bin/ara1858 plan exemplo/plano.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
