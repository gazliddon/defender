GAZM ?= gazm

.PHONY: all build verify
all: verify

build:
	cd .. && "$(GAZM)" build

verify: build
	python3 verify.py
