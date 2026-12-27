# Building Defender with Gazm

Run `gazm build` at the repository root with Gazm 0.12.2. The main and sound targets
produce eleven 6809 images and one 6800 image in `roms/`. The original build in the
parent Makefile remains available separately.

- `main.gazm` loads the macros and physical ROM offsets before `roms.src` selects
  each bank. The main code uses separate scopes for overlapping logical addresses.
- `sound.gazm` assembles `vsndrm1.src`. Its RAM overlays start at the same
  origin. The documented rounding correction from the parent Makefile is
  encoded directly in the table so the output needs no postprocessing.
- `make -C gasmsrc` from the repository root builds and verifies every output
  against the original Makefile's checksums. Set `GAZM` to an absolute path
  to test another build of the assembler.
