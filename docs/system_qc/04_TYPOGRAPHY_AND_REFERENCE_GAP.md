# 04 — Typography and Reference Gap

## Typography audit

| Capability | Status | Evidence/limitation |
|---|---|---|
| Vietnamese/English OCR | FOUND / NOT_TESTED | `typography_engine.run_vietnamese_ocr` calls Tesseract `vie+eng`; local traineddata exists. Stylized text can fail; not run in audit. |
| Text boxes | PARTIAL | Line/word bbox and confidence; boxes need not separate fill from effects. |
| Text role | PARTIAL | Names/heuristics and largest-two-size hierarchy check; no robust semantic role classifier. |
| Font inventory | FOUND | Scans project and Windows TTF/OTF. |
| Font match | PARTIAL | `match_local_font` selects candidates from style flags; explicitly not exact source match. |
| Style/effects estimate | PARTIAL | Color/outline/rotation/weight estimate from raster; perspective, kerning and layered FX uncertain. |
| Editable Type | PARTIAL | Bridge can map `text_data` to TySh; only suitable layers become native type. Verify in Photoshop. |
| Vietnamese spelling QA | MISSING as independent check | OCR confidence exists; no approved-copy spell/glossary diff found. |
| Reconstruction | PARTIAL | Can preserve raster original and produce text candidate; OCR/font/effect errors propagate. |

### Practical next step

Keep source crop immutable. Store raw OCR separately from user-approved copy; line confidence, bbox, role candidate, font candidates, weight/style/size/tracking/alignment/color/effect estimates and editability class. Ask user on low-confidence text/diacritics. QC separately measures string accuracy, overflow, contrast, font availability, native/raster class and Photoshop readback.

## Reference audit

`reference_analyzer.py` downsamples, computes K-means palette, 3×3 edge energy/focal region/symmetry, whitespace proxy, border luminance/mood, basic glow/shadow and typography-band hints, then suggests a layout. Generate can call it for reference paths.

Status **PARTIAL**: useful measurable visual cues, not full interpretation of image treatment, font style, brand voice, graphic language or design intent. `create_reference_brief` supports role/learn/do-not-copy fields but app workflow/approval is not confirmed.

### Blueprint extension proposal

Record reference id/path/hash/role; learn and avoid aspects; observed palette, hierarchy, focal regions, grid/spacing, type candidates, image/light treatment, motifs; confidence/evidence coordinates; mapping to new content; reviewer status/note tied to revision. Do not claim exact font or hidden intent from pixels.
