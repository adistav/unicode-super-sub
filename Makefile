BINARY     = $(HOME)/.local/bin/type-unicode
SWIFT_SRC  = type-unicode.swift
KARABINER_DIR = $(HOME)/.config/karabiner/assets/complex_modifications
KARABINER_JSON = superscript_subscript.json
REPO = $(shell pwd)

.PHONY: all build karabiner ahk xcompose xcompose-install install symlinks clean linux-install

all: build karabiner

build:
	swiftc -O $(SWIFT_SRC) -o $(BINARY)

karabiner:
	python3 gen_karabiner.py > $(KARABINER_JSON)

# Windows: regenerate the AutoHotkey v2 script (copy it to Windows and run it)
ahk:
	python3 gen_autohotkey.py > unicode_super_sub.ahk

# Linux, no daemon (X11 and Wayland): Compose-key version of the symbol modes
xcompose:
	python3 gen_xcompose.py > unicode_super_sub.XCompose

# Adds an include of this repo's file to ~/.XCompose (never overwrites an existing one)
xcompose-install: xcompose
	@if [ ! -e $(HOME)/.XCompose ]; then printf 'include "%%L"\ninclude "$(REPO)/unicode_super_sub.XCompose"\n' > $(HOME)/.XCompose; echo "Created ~/.XCompose"; \
	elif grep -q unicode_super_sub.XCompose $(HOME)/.XCompose; then echo "~/.XCompose already includes it"; \
	else echo "~/.XCompose exists; add this line to it yourself:"; echo '  include "$(REPO)/unicode_super_sub.XCompose"'; fi
	@echo "Now pick a Compose key, e.g. Menu: see README (Compose key)."

# Linux (X11): needs `sudo apt install python3-xlib`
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
