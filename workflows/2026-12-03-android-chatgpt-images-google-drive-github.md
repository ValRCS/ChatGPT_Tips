# Android: publish ChatGPT images to GitHub through Google Drive

**Observation date:** 2026-12-03 (Europe/Riga, UTC+02:00)  
**Status:** Successful end-to-end workflow, as reported by the operator.  
**Environment:** ChatGPT Plus, native Android application, Samsung Galaxy A56, Google Drive and GitHub connectors. No desktop computer or local Git checkout required.

## Summary

A generated hero image can be published to a canonical GitHub repository from Android alone. The key is to save the real image locally first, upload that file through the Android file manager or Drive, and then instruct ChatGPT to transfer the binary from Drive to GitHub. The operator confirmed successful image transfer with matching hashes, i.e. no byte loss. The precise checksum values, algorithm, file size and destination commit were not recorded in this note; the successful transfer is operator-reported, not independently re-run during documentation.

## Working procedure

1. Generate and approve the image in the ChatGPT Android application.
2. Open the image and use **Save** (download/down-arrow action) to write the actual image to the Android device.
3. Open Samsung **My Files** (or Android Files), locate the saved image under recent files, images or downloads, and open it to confirm it is a real image.
4. Upload that file to a private Google Drive staging folder. Either share the selected local image from Files to Drive or use Drive's Upload action and select the image through the Android file picker.
5. Return to the ChatGPT project containing the canonical repository link. Instruct ChatGPT to identify the uploaded file and commit it under the correct repository path.
6. Have ChatGPT verify the source and committed bytes by comparing hashes, confirm the destination path and report the commit SHA. Check the image renders correctly.

```mermaid
flowchart TD
    A[Generate image in ChatGPT Android] --> B[Save actual image locally]
    B --> C[Samsung My Files or Android Files]
    C --> D[Private Google Drive staging folder]
    D --> E[ChatGPT Drive connector]
    E --> F[GitHub connector binary transfer]
    F --> G[Commit to canonical repository]
    G --> H[Verify hashes and rendering]
```

## Important failure mode: sharing a link rather than the image

An earlier experiment using ChatGPT's sharing flow produced a 56-byte file with MIME type `text/plain` containing a ChatGPT URL. Giving it a `.png` extension did not convert it to an image. This failure was directly verified through the Drive connector by checking metadata and reading its contents.

The remedy is to separate the **Save image** operation from **Upload to Drive**, using the local file manager as the intermediate step. A successful upload should have a suitable image MIME type (e.g. `image/png`), a plausible byte size and an actual image preview. MIME type and extension alone are not proof of byte integrity.

## Connector implementation

The available GitHub connector exposes binary-capable Git data operations, including blob creation with Base64 encoding, tree creation, commit creation and reference updates. The Drive connector exposes raw file retrieval. A programmatic handoff can pass the returned binary representation between connector operations without requiring the model to reproduce a multi-megabyte Base64 string in its response.

This is a plausible implementation route supported by the connector interfaces inspected on the observation date; the exact internal sequence used in the successful transfer was not recorded here. Do not use the UTF-8-only file creation operation to store a Base64 string as if it were an image.

For integrity verification, prefer SHA-256 computed over the actual file bytes at both ends. An exact comparison of canonical Base64 payloads is also sufficient to establish byte equality. Do not compare a Git blob SHA directly with a raw-file SHA-256: Git object hashing includes an object header and may use a different algorithm.

## Reusable prompt

> Locate the image I just uploaded to my private Google Drive staging folder. Inspect the canonical GitHub repository for this project and determine the correct image path and naming convention. Transfer the actual binary image without conversion or recompression, commit it, and verify that the source and committed file bytes match. Return the destination path, file size, checksum comparison, commit SHA and link. Do not substitute a ChatGPT URL, placeholder or Base64 text file. Do not overwrite an existing image unless explicitly requested.

## Guardrails and future tests

- Keep staging files private; public sharing links and personal access tokens in chat are not required.
- Publish only explicitly approved artifacts to the intended repository and branch.
- Do not silently resize or recompress when byte preservation is requested.
- If a transformation is requested, verify the transformed output against the committed bytes instead of expecting its hash to match the original.
- Do not claim a successful transfer solely on the basis of a commit SHA.

Not yet established by this experiment: fully automatic ChatGPT-to-Drive transfer without the manual local save/upload, resizing or format conversion within the same workflow, batch transfer, maximum practical binary payload size, other file formats, or whether Work/Dots can eliminate the manual step. These are separate follow-up experiments, not prerequisites for the confirmed Android workflow.

## References

- [OpenAI: Images in ChatGPT](https://help.openai.com/en/articles/11084440-images-in-chatgpt)
- [Google: Upload files and folders to Google Drive on Android](https://support.google.com/drive/answer/2424368?co=GENIE.Platform%3DAndroid)
- [GitHub REST API: Git blobs](https://docs.github.com/en/rest/git/blobs)

## Follow-up investigation

See [Agentic image processing and binary publishing: capability test and roadmap](../experiments/2026-12-03-agentic-image-processing-and-binary-publishing.md) (2026-12-03) for the direct retrieval experiment, deterministic image processing proposal, and future proof-of-concept stages.
