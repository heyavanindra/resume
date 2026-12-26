PDFLATEX ?= $(or $(shell command -v pdflatex),$(firstword $(wildcard $(HOME)/.TinyTeX/bin/*/pdflatex)),pdflatex)
BUILD_DIR := .build

.PHONY: all text check

all: resume.pdf

resume.pdf: resume.tex Makefile
	@mkdir -p $(BUILD_DIR)
	@for pass in 1 2; do \
		"$(PDFLATEX)" -interaction=nonstopmode -halt-on-error -file-line-error \
			-output-directory=$(BUILD_DIR) $< > $(BUILD_DIR)/pdflatex.log 2>&1 \
			|| { tail -n 30 $(BUILD_DIR)/pdflatex.log >&2; exit 1; }; \
	done
	@cp $(BUILD_DIR)/resume.pdf $@

text: resume.pdf
	@pdftotext -layout $< -

check: resume.pdf
	@info=$$(LC_ALL=C pdfinfo $<) && \
		pages=$$(printf '%s\n' "$$info" | awk '/^Pages:/ { print $$2 }') && \
		{ test "$$pages" = 1 || { printf 'Expected one page, found %s.\n' "$$pages" >&2; exit 1; }; }
	@mkdir -p $(BUILD_DIR)
	@pdftotext -layout $< $(BUILD_DIR)/resume.txt
	@grep -q '[^[:space:]]' $(BUILD_DIR)/resume.txt || { echo 'No extractable text in resume.pdf.' >&2; exit 1; }
	@echo 'Verified one page and extractable text in resume.pdf.'
