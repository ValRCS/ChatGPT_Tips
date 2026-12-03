# Agentic image processing and binary publishing: capability test and roadmap

**Observation date:** 2026-12-03 (Europe/Riga, UTC+02:00)  
**Environment:** ChatGPT Plus, Android and regular Chat, connected GitHub and Google Drive.  
**Status:** Baseline publishing confirmed; image optimization architecture proposed; direct retrieval experiment blocked.

## 1. Starting point and objectives

The [Android publishing workflow](../workflows/2026-12-03-android-chatgpt-images-google-drive-github.md) establishes an operator-confirmed, byte-preserving image transfer from ChatGPT via Samsung My Files and private Google Drive to GitHub. It works without a desktop machine. The original sharing failure (a 56-byte text file containing a URL) is documented there.

Two independently valuable improvements remain:

- P1: deterministic resizing, format conversion and compression controlled by natural-language instructions.
- P2: eliminate manual save, file selection and upload on Android, ideally using the generated image directly.
- P3: combine these into a command-driven publication pipeline, with explicit user approval, destination selection, reference updates and verification.

Example target command: “Convert the approved hero image to JPEG at quality 90, limit width to 1600 pixels without upscaling, publish it in the canonical course repository, update the page reference, verify and commit.”

## 2. Direct retrieval experiment (observed)

A read-only Library listing in the current Chat context returned a generated PNG created on 2026-12-01, with image/png MIME type, model-generated metadata and a size of 2,082,333 bytes. The subsequent attempt to materialize the original raw file into the processing container returned no artifacts and the following diagnostic:

> This Project file does not have an authorized raw-byte materialization path.

| Step | Result |
| --- | --- |
| Discover previously generated image in Library | Successful |
| Read filename, size, MIME type and generation metadata | Successful |
| Materialize original binary into processing environment | Blocked |
| Process or upload the retrieved binary | Not attempted; prerequisite failed |

No files were modified in this experiment. Private filename, file identifiers and paths are omitted from this public report. This demonstrates that metadata discovery and authorized raw-byte access are separate capabilities. It does not establish a universal limitation across every image, account, Work task, or newly generated image in the same conversation.

## 3. Image processing engine

Use conventional deterministic software, not an image-generation model, for exact geometric and encoding transformations. Python Pillow is the preferred initial implementation; ImageMagick, Sharp and libvips are alternatives.

Proposed configurable defaults (not measured or yet adopted as a mandatory policy):

| Parameter | Default |
| --- | --- |
| Format | JPEG or WebP; PNG for lossless output when needed |
| Maximum width | 1600 px, configurable |
| Upscaling | Disabled |
| Aspect ratio | Preserved |
| JPEG quality | 90 |
| JPEG chroma subsampling | 4:4:4 for text-heavy images |
| JPEG encoding | Optimized, progressive |
| Original file | Retain privately when requested |
| Transparency in JPEG | Composite onto an explicitly selected background |
| Overwrite | Disabled unless expressly authorized |

Encoder quality 90 is not a percentage of visual information retained. Quality and file-size savings should be measured on representative hero images, particularly text and diagrams. Record input/output dimensions, byte sizes, encoder/version/options and SHA-256. For a lossy conversion, the output checksum is expected to differ from the source; compare the processed output with the published file instead.

## 4. GitHub Actions architecture

The connected GitHub interface exposes text commits, binary blob creation, tree/commit creation, branch operations, workflow-run inspection, job logs, artifact downloads and failed-job reruns. No direct new-workflow dispatch operation was exposed in the inspected tool catalog. This is a connector-specific observation, not a limitation of GitHub's REST API.

A path-filtered push trigger can therefore be used as the control plane: the agent commits a source image or refers to an existing source and writes a validated JSON manifest. The workflow consumes the request, runs Pillow, verifies the output, and emits the processed binary plus a structured report. This requires repository Actions enablement and suitable write permissions; test whether the actual connector-originated push triggers the workflow. Retain manual workflow_dispatch as a fallback.

```mermaid
flowchart TD
    A[Approved image in Drive or GitHub] --> B[ChatGPT commits processing request]
    B --> C[Path-filtered GitHub Actions trigger]
    C --> D[Pillow processing and verification]
    D --> E[Processed image and JSON report]
    E --> F[Agent verifies and publishes]
    F --> G[Canonical repository and updated page references]
```

Illustrative manifest (synthetic paths):

```json
{
  "request_id": "2026-12-03-example",
  "source": "incoming/example-hero.png",
  "destination": "assets/images/example-hero.jpg",
  "operations": {
    "format": "jpeg",
    "quality": 90,
    "max_width": 1600,
    "allow_upscaling": false,
    "preserve_aspect_ratio": true,
    "optimize": true,
    "progressive": true,
    "subsampling": "4:4:4"
  },
  "verify": true,
  "overwrite": false
}
```

The proposed separation is a private reusable processing repository or staging branch for temporary inputs and outputs, followed by agent-directed publication to the canonical project. Avoid embedding the large original PNG into each course repository's permanent history. Committed temporary files remain in Git history after ordinary deletion; use Actions artifacts with limited retention or another temporary store where practical.

For GitHub Pages, pushes made using a workflow's standard GITHUB_TOKEN do not trigger a new Pages build in the usual branch-publishing workflow. Design and test the deployment trigger explicitly; a separate publishing commit through the connector or a Pages deployment workflow may be necessary. Do not silently introduce broader credentials merely to trigger a build.

A central processing repository could contain a pinned Python environment, image processing module, JSON schema, unit tests, workflow, request directory and reporting logic. It would be model-agnostic and require no LLM API inside the runner. Cross-repository publication needs appropriate repository-scoped authorization; the runner's default token is not automatically authorized to write other repositories.

**Unverified bridge:** an Actions artifact download returns a file reference for ZIP bytes, which does not by itself prove the connector can extract the image and pass it to the GitHub blob API. First test an output committed to a staging branch (where binary reads can be tested), and separately investigate direct artifact or Work-based transfer. Never equate a file reference with raw-byte access.

Security: validate input paths against traversal/symlinks, restrict formats, pixel dimensions and file size, use strict schema validation and allowlisted destinations, pin dependencies/actions, minimize token scopes, avoid arbitrary shell commands from manifests, and require explicit authorization before overwriting or publishing. Use unique request IDs, idempotency checks and concurrency controls.

## 5. Alternative native approaches

| Approach | Benefit | Open issue |
| --- | --- | --- |
| Regular Chat with Python/Pillow | No external runner | Original bytes and transformed-output connector handoff |
| Work cloud environment | Potential direct file processing and authenticated browser publication | Can it access the original and upload the processed file? |
| Dots | Persistent project routing, preferences and orchestration | Does not itself guarantee binary transport; permissions require care |
| Android automation | May reduce manual operation to pressing Save | Device-specific storage, background execution and Drive authentication |
| GitHub Actions | Reproducible, model-agnostic and command-driven | Trigger, result transport, permissions and deployment verification |

Try Work before adding unnecessary custom infrastructure. Keep the confirmed Android/Drive path as a fallback. The failed regular-Chat retrieval is not evidence that Work or Dots will fail in the same manner.

## 6. Proposed experimental roadmap

| ID | Test | Success criterion | Status |
| --- | --- | --- | --- |
| P0 | Android → Drive → GitHub | Matching source and committed bytes | Operator-confirmed |
| P1.1 | Process existing GitHub PNG in Actions | Valid JPEG/WebP, correct dimensions, report | Proposed |
| P1.2 | Submit manifest through Chat | Connector-originated commit starts workflow | Proposed |
| P1.3 | Publish processed image | Output byte equality, references and rendering verified | Proposed |
| P2.1 | Attach generated Library image to Work | Original file available without Android filesystem | Proposed |
| P2.2 | Work → GitHub | Actual binary commit with hash verification | Proposed |
| P2.3 | Direct generated-image → Drive | File reference accepted without manual upload | Proposed |
| P3.1 | Dot standing instructions | Repeatable authorized publication | Proposed |
| P3.2 | Dictated complete publishing command | Zero manual file handling after image approval | Proposed |

Prioritize a small proof of concept on an existing non-sensitive image. A user-approved source must be acquired, decoded, transformed, verified and published. Measure input/output sizes and actual elapsed times rather than assuming savings or runner costs. Test lossless transfers separately from intentional compression.

## 7. Conclusion

Run two parallel tracks: deterministic processing (Pillow and optionally GitHub Actions) and native agentic transport (Library, Work, Dots, connector file references). The former can be useful independently of OpenAI product changes. The latter is currently blocked in the tested Chat context by raw-byte retrieval authorization. No workflow, utility repository, or processing pipeline has been implemented in this investigation.

## References

- [OpenAI: Images in ChatGPT](https://help.openai.com/en/articles/11084440-images-in-chatgpt)
- [GitHub Actions: Events that trigger workflows](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows)
- [GitHub Actions: Triggering a workflow](https://docs.github.com/en/actions/using-workflows/triggering-a-workflow)
- [GitHub Pages: Configuring a publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [GitHub REST API: Git blobs](https://docs.github.com/en/rest/git/blobs)
- [Pillow: Image file formats and JPEG encoder options](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#jpeg)
