# Text recognition program

Unchanged copies of Tesseract.js, used by the playground's reading test. They are here so the page never contacts another company's server. Licences are in `LICENSES.txt`.

| File | npm package and folder | SHA-256 |
|---|---|---|
| `tesseract.min.js` | `tesseract.js@7.0.0/dist/` | `000c27d9cd0def655f77b36c72a389c0ab13793aa31cb4d7aab56d09c0afbc7e` |
| `worker.min.js` | `tesseract.js@7.0.0/dist/` | `576b7df7e3393e137e51849357c9adb53fe7ac1bb69bfa06cf3d61520f182c6d` |
| `tesseract-core-simd-lstm.wasm.js` | `tesseract.js-core@7.0.0/` | `c58b46a4c796c0b8afccf77591d5b875b6896b45d402bbce8caa6f5362447b38` |
| `eng.traineddata.gz` | `@tesseract.js-data/eng@1.0.0/4.0.0_best_int/` | `45b4cb346724ac1774f1c36f42f182b887bcdb28ebe63e6fff90ac41f3fcff91` |

To update, download the new versions from npm, replace the checksums, and check the reading test in a browser. Only one build of the program is kept. It needs WebAssembly SIMD, which every browser that can show the playground has.
