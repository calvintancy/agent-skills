---
name: macos-tesseract-sandbox-tmp-read
description: "Diagnose Tesseract or Leptonica read failures on macOS when an image exists in a temporary directory but the OCR process cannot open it."
---

# Isolate an OCR file access failure

Errors such as `fopenReadStream`, `findFileFormat` or `pixRead` can reflect file access, incomplete output or decoding. Confirm the writer has finished, the image is nonempty and the exact path is passed as a single argument. Inspect the resolved path, including any symlinks.

1. Use a small synthetic image with known text. Confirm the OCR engine and requested language are installed. Run the same reader in the same execution context for each comparison.
2. Place identical fixture bytes in a temporary directory and an authorized workspace directory when both locations are available. Verify the digests and run OCR on each.

```sh
shasum -a 256 "$temporary_image" "$workspace_image"
tesseract "$temporary_image" stdout
tesseract "$workspace_image" stdout
```

3. If only one location works, investigate each process's filesystem permissions, working directory and sandbox boundaries. Configure the writer and reader to share an approved private directory. Keep permissions restrictive and remove the test copies after verification.
4. If both fail, check decoding with another local reader, file integrity, language data and `tesseract --version`. If both succeed, reproduce the original process sequence with the fixture and check file lifetime and cleanup timing.

Keep real document contents out of diagnostic output. Do not weaken sandbox settings to test a path.
