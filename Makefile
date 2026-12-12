.PHONY: all dataset figures notebook clean

all: dataset figures notebook

dataset:
	python src/build_dataset.py

figures:
	python src/analysis.py

notebook:
	cd notebooks && jupyter nbconvert --to notebook --execute --inplace analysis.ipynb

clean:
	rm -f data/processed/*.csv reports/tables/*.csv reports/figures/*.png
