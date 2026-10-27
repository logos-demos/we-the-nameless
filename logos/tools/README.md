# Source recovery

Existing editions build from the captured inputs in `sources/`; these tools are only for acquisition or deliberate recovery. They never build a book or upload anything.

```sh
make -C logos fetch                 # requested + registered supplemental Git checkouts
python3 logos/tools/fetch_ebl.py     # recover full raw eBL display snapshots
python3 logos/tools/project_ebl.py   # retain reconstruction, English, source labels and a manuscript
python3 logos/tools/render_cuneiform.py
python3 logos/tools/fetch_bonsall.py # archived HKU chapters 57–120; local English OCR
```

Import the changed captures with the book’s `make import`, inspect `corpus.json` and `alignment-review.csv`, then explicitly request artifact builds. Raw eBL snapshots, scan PDFs and network caches are ignored by Git. The smaller eBL projection, cuneiform conversion results, OCR text and provenance are retained as inputs. Source changes invalidate existing edition evidence.

Bonsall scans use the archived public HKU chapter URLs recorded in `sources/bonsall/provenance.json`; OCR uses 160 dpi grayscale, Tesseract English and segmentation mode 3. The import removes running page-number lines and joins words broken across OCR lines. It does not claim human proofreading.

The eBL scripts preserve chapter credits and reconstruction damage. Sign rendering uses the public eBL converter on an identified manuscript transcription. Commentarial protocols are avoided when selecting a witness; remaining unsupported readings keep a visible `x` or omit the optional sign rendering while retaining the Akkadian. Converter URLs and original ATF remain in the input JSON.

All new Git clones live beneath `src/`. Existing checkouts are never pulled, reset or switched by `make fetch`. Additional checkouts can be restored at their recorded commits and sparse patterns from `sources/repositories.json`. The ordered Itihāsa source is the `gh-pages` branch; its repository alias is `itihasa-original`.
