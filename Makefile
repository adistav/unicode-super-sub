BINARY     = $(HOME)/.local/bin/type-unicode
SWIFT_SRC  = type-unicode.swift
KARABINER_DIR = $(HOME)/.config/karabiner/assets/complex_modifications
KARABINER_JSON = superscript_subscript.json
REPO = $(shell pwd)

.PHONY: all build karabiner ahk install symlinks clean linux-install

all: build karabiner

build:
	swiftc -O $(SWIFT_SRC) -o $(BINARY)

karabiner:
	python3 gen_karabiner.py > $(KARABINER_JSON)

# Windows: regenerate the AutoHotkey v2 script (copy it to Windows and run it)
ahk:
	python3 gen_autohotkey.py > unicode_super_sub.ahk

# Linux (X11): needs `sudo apt install xdotool python3-xlib`
linux-install:
	@mkdir -p $(HOME)/.config/autostart
	@printf '[Desktop Entry]\nType=Application\nName=Unicode super/sub\nExec=python3 $(REPO)/unicode_super_sub_x11.py\n' > $(HOME)/.config/autostart/unicode-super-sub.desktop
	@echo "Autostart entry created; log out/in, or run: python3 $(REPO)/unicode_super_sub_x11.py &"

# Full install from scratch (run once on a new machine)
install: symlinks build karabiner
	@echo ""
	@echo "Done. Now in Karabiner-Elements:"
	@echo "  Complex Modifications → Add rule → 'Superscript and Subscript' → Enable"

symlinks:
	@mkdir -p $(HOME)/.local/bin $(KARABINER_DIR)
	@ln -sf $(REPO)/$(SWIFT_SRC) $(HOME)/.local/bin/$(SWIFT_SRC)
	@ln -sf $(REPO)/$(KARABINER_JSON) $(KARABINER_DIR)/$(KARABINER_JSON)
	@echo "Symlinks created."

clean:
	rm -f $(BINARY)
