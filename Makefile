build:
	python render_schedule.py > schedule.md && HOST=127.0.0.1 jupyter-book build --html --strict

plots:
	python static_plots.py

clean:
	rm -rf _build && rm -rf __pycache__

env:
	pip list --format=freeze > requirements.txt # pip freeze > requirements.txt

docker:
	docker build . --platform linux/amd64 -t yanivyacoby/wellesley-cs345

serve:
	python render_schedule.py > schedule.md && jupyter-book start
